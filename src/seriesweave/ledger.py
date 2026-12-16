"""Local SQLite simulation. One target, bounded history, no outbound effects."""

import json
import os
import re
import sqlite3
from collections.abc import Callable
from dataclasses import astuple, dataclass
from pathlib import Path

from .intake import Intake, Snapshot, digest, fixture, require

Hook = Callable[[str], None]
STEPS = ("begin", "approval", "history", "audit", "outbox", "head", "precommit")
RESTORE = ("copy", "integrity", "policy")
MAX_HISTORY = 256


def noop(stage: str) -> None:
    pass


def connect(root: Path, name: str = "live") -> sqlite3.Connection:
    """Only called in a newly allocated, owner-private scratch directory."""
    require(
        name in ("live", "restore", "backup")
        and root.is_absolute()
        and root.resolve() == root,
        "unsafe_path",
    )
    st = root.stat()
    require(st.st_uid == os.getuid() and not st.st_mode & 0o077, "unsafe_directory")
    path = root / (name + ".db")
    for suffix in ("", "-journal", "-shm", "-wal"):
        file = Path(str(path) + suffix)
        require(
            not file.is_symlink()
            and (not file.exists() or (file.is_file() and file.stat().st_nlink == 1)),
            "unsafe_path",
        )
    db = sqlite3.connect(path, timeout=0.1, isolation_level=None)
    db.execute("PRAGMA synchronous=FULL")
    db.execute("PRAGMA max_page_count=8192")
    db.setlimit(sqlite3.SQLITE_LIMIT_LENGTH, 1024 * 1024)
    return db


@dataclass(slots=True)
class Authority:
    """Process-local stand-in for a current policy and independent checkpoint."""

    epoch: int = 1
    allowed: bool = True
    latest: int = 0
    root: str = ""
    delivered: int = 0
    clock: int = 0


@dataclass(frozen=True, slots=True)
class Approval:
    key: str
    digest: str
    op: str
    nonce: str
    expires: int
    parent: int
    epoch: int
    actor: str = "reviewer"


def _hash(*fields: object) -> str:
    return digest(json.dumps(fields, separators=(",", ":")).encode())


class Ledger:
    def __init__(self, db: sqlite3.Connection, authority: Authority):
        self.db = db
        self._intake = Intake(db)
        self.auth = authority
        self.epoch = authority.epoch
        self.approvals: set[Approval] = set()
        self.role = Path(db.execute("PRAGMA database_list").fetchone()[2]).stem
        self.ready = self.role == "live" and self.epoch == 1
        db.executescript("""
        CREATE TABLE IF NOT EXISTS commits(
          seq INTEGER PRIMARY KEY CHECK(seq BETWEEN 1 AND 256),
          edition TEXT NOT NULL REFERENCES editions(id),
          op TEXT UNIQUE NOT NULL, nonce TEXT UNIQUE NOT NULL,
          ticket TEXT NOT NULL, seal TEXT NOT NULL UNIQUE
        ) STRICT;
        CREATE TABLE IF NOT EXISTS audit(
          seq INTEGER PRIMARY KEY REFERENCES commits(seq), seal TEXT NOT NULL
        ) STRICT;
        CREATE TABLE IF NOT EXISTS outbox(
          seq INTEGER PRIMARY KEY REFERENCES commits(seq), seal TEXT NOT NULL
        ) STRICT;
        CREATE TABLE IF NOT EXISTS inbox(
          seq INTEGER PRIMARY KEY REFERENCES outbox(seq), seal TEXT NOT NULL
        ) STRICT;
        CREATE TABLE IF NOT EXISTS head(
          target TEXT PRIMARY KEY CHECK(target='orders'),seq INTEGER NOT NULL REFERENCES commits(seq)
        ) STRICT;
        CREATE TRIGGER IF NOT EXISTS commits_fixed BEFORE UPDATE ON commits
        BEGIN SELECT RAISE(ABORT,'immutable'); END;
        CREATE TRIGGER IF NOT EXISTS commits_kept BEFORE DELETE ON commits
        BEGIN SELECT RAISE(ABORT,'immutable'); END;
        CREATE TRIGGER IF NOT EXISTS audit_fixed BEFORE UPDATE ON audit
        BEGIN SELECT RAISE(ABORT,'immutable'); END;
        CREATE TRIGGER IF NOT EXISTS audit_kept BEFORE DELETE ON audit
        BEGIN SELECT RAISE(ABORT,'immutable'); END;
        """)

    def receive(self, snap: Snapshot, received: int) -> str:
        self.verify()
        last = self.db.execute(
            "SELECT received FROM receipts ORDER BY seq DESC LIMIT 1"
        ).fetchone()
        require(
            type(received) is int and (not last or received >= last[0]),
            "invalid_receipt_order",
        )
        require(snap == fixture(snap.key), "untrusted_edition")
        require(
            self.db.execute("SELECT COUNT(*) FROM receipts").fetchone()[0] < 1024,
            "receipt_limit",
        )
        return self._intake.receive(snap, received)

    def _guard(self) -> None:
        require(
            self.ready and self.auth.allowed is True and self.epoch == self.auth.epoch,
            "closed",
        )

    def _check(self) -> tuple[int, str, int]:
        """Recompute the chain, pinned payloads, target, events and inbox prefix."""
        db = self.db
        require(
            db.execute("PRAGMA quick_check").fetchone() == ("ok",)
            and db.execute("PRAGMA foreign_key_check").fetchone() is None,
            "corrupt_store",
        )
        seen: set[str] = set()
        previous = -1
        for i, (seq, key, pin, status, received) in enumerate(
            db.execute("SELECT seq,id,hash,status,received FROM receipts ORDER BY seq"),
            1,
        ):
            require(
                i == seq
                and received >= previous
                and i <= 1024
                and pin == fixture(key).digest
                and status == ("duplicate" if key in seen else "stored"),
                "corrupt_receipt",
            )
            if key not in seen:
                require(self._intake.read(key) == fixture(key), "untrusted_edition")
            seen.add(key)
            previous = received
        require(
            len(seen) == db.execute("SELECT count(*) FROM editions").fetchone()[0],
            "missing_receipt",
        )
        parent = ""
        count = delivered = 0
        rows = db.execute("""SELECT c.seq,c.edition,c.op,c.nonce,c.ticket,c.seal,a.seal,o.seal,i.seal
              FROM commits c LEFT JOIN audit a USING(seq)
              LEFT JOIN outbox o USING(seq) LEFT JOIN inbox i USING(seq) ORDER BY c.seq""")
        for seq, key, op, nonce, ticket, seal, audit, event, effect in rows:
            count += 1
            snap = self._intake.read(key)
            require(snap == fixture(key), "untrusted_edition")
            expected = _hash(parent, seq, key, snap.digest, op, nonce, ticket)
            require(
                seq == count and seal == expected == audit == event, "corrupt_chain"
            )
            if effect is not None:
                delivered += 1
                require(effect == seal and delivered == seq, "corrupt_inbox")
            parent = seal
        head = db.execute("SELECT seq FROM head WHERE target='orders'").fetchone()
        require(head == ((count,) if count else None), "corrupt_head")
        return count, parent, delivered

    def _current(self) -> tuple[int, str, int]:
        self._guard()
        point = self._check()
        require(
            point == (self.auth.latest, self.auth.root, self.auth.delivered),
            "checkpoint_mismatch",
        )
        return point

    def verify(self) -> int:
        with self.db:
            self.db.execute("BEGIN")
            return self._current()[0]

    def preview(self, key: str, op: str, nonce: str, expires: int) -> Approval:
        require(
            all(re.fullmatch("[A-Za-z0-9_-]{1,48}", v) for v in (op, nonce))
            and type(expires) is int
            and 0 < expires < 2**63,
            "invalid_approval",
        )
        parent = self.verify()
        snap = self._intake.read(key)
        require(
            snap == fixture(key) and len(self.approvals) < MAX_HISTORY,
            "invalid_preview",
        )
        approval = Approval(key, snap.digest, op, nonce, expires, parent, self.epoch)
        self.approvals.add(approval)
        return approval

    def commit(self, p: Approval, now: int, hook: Hook = noop) -> int:
        db = self.db
        require(
            type(p) is Approval
            and all(type(x) is int for x in (p.epoch, p.parent, p.expires))
            and all(
                type(x) is str and len(x) <= 64
                for x in (p.key, p.digest, p.op, p.nonce, p.actor)
            ),
            "invalid_approval",
        )
        ticket = _hash(*astuple(p))
        with db:
            db.execute("BEGIN IMMEDIATE")
            count, root, _ = self._current()
            hook("begin")
            require(
                type(now) is int and self.auth.clock <= now < 2**63, "invalid_clock"
            )
            require(p.actor == "reviewer" and p.epoch == self.epoch, "invalid_approval")
            prior = db.execute(
                "SELECT seq,ticket FROM commits WHERE op=?", (p.op,)
            ).fetchone()
            if prior:
                require(prior[1] == ticket, "operation_conflict")
                self._guard()
                return prior[0]
            require(
                p in self.approvals and type(now) is int and 0 <= now < p.expires,
                "invalid_approval",
            )
            require(count == p.parent and count < MAX_HISTORY, "stale_or_full")
            require(
                not db.execute(
                    "SELECT 1 FROM commits WHERE nonce=?", (p.nonce,)
                ).fetchone(),
                "reused_nonce",
            )
            snap = self._intake.read(p.key)
            require(
                snap.digest == p.digest and snap == fixture(p.key), "corrupt_edition"
            )
            hook("approval")
            seq = count + 1
            seal = _hash(root, seq, p.key, p.digest, p.op, p.nonce, ticket)
            db.execute(
                "INSERT INTO commits VALUES(?,?,?,?,?,?)",
                (seq, p.key, p.op, p.nonce, ticket, seal),
            )
            hook("history")
            db.execute("INSERT INTO audit VALUES(?,?)", (seq, seal))
            hook("audit")
            db.execute("INSERT INTO outbox VALUES(?,?)", (seq, seal))
            hook("outbox")
            db.execute(
                "INSERT INTO head VALUES('orders',?) ON CONFLICT(target) DO UPDATE SET seq=excluded.seq",
                (seq,),
            )
            hook("head")
            hook("precommit")
            self._guard()
        self.auth.clock = now
        self.auth.latest = seq
        self.auth.root = seal
        self.approvals.discard(p)
        hook("reply")
        return seq

    def read(self, seq: int) -> Snapshot:
        with self.db:
            self.db.execute("BEGIN")
            count = self._current()[0]
            require(type(seq) is int and 1 <= seq <= count, "not_committed")
            key = self.db.execute(
                "SELECT edition FROM commits WHERE seq=?", (seq,)
            ).fetchone()[0]
            snap = self._intake.read(key)
            self._guard()
            return snap

    def deliver(self, seq: int, hook: Hook = noop) -> bool:
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            count, _, done = self._current()
            require(
                type(seq) is int and 1 <= seq <= min(done + 1, count), "out_of_order"
            )
            if seq <= done:
                return False
            self.db.execute(
                "INSERT INTO inbox SELECT seq,seal FROM outbox WHERE seq=?", (seq,)
            )
            hook("effect")
            self._guard()
        self.auth.delivered = seq
        return True

    def backup(self, dest: "Ledger") -> tuple[int, str, int]:
        self._guard()
        require(
            dest.role == "backup" and dest.auth is self.auth and not dest.ready,
            "unsafe_backup",
        )
        self.db.backup(dest.db)
        return dest._verified_copy()

    def _verified_copy(self) -> tuple[int, str, int]:
        point = self._check()
        require(
            point == (self.auth.latest, self.auth.root, self.auth.delivered),
            "stale_copy",
        )
        return point

    def restore(
        self, dest: "Ledger", point: tuple[int, str, int], hook: Hook = noop
    ) -> None:
        require(
            self.role == "backup"
            and dest.role == "restore"
            and dest.auth is self.auth
            and not dest.ready
            and self.auth.allowed is True
            and self.epoch == self.auth.epoch,
            "unsafe_restore",
        )
        require(self._verified_copy() == point, "wrong_checkpoint")
        self.db.backup(dest.db)
        hook("copy")
        require(dest._verified_copy() == point, "bad_copy")
        hook("integrity")
        hook("policy")
        require(
            self.auth.allowed is True
            and self.epoch == self.auth.epoch
            and dest._verified_copy() == point,
            "closed",
        )
        self.auth.epoch += 1
        dest.epoch = self.auth.epoch
        dest.ready = True
