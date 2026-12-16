import unittest
from datetime import date

from seriesweave.history import Graph, Timeline, impact
from seriesweave.intake import Fault, decode, fixture


class HistoryTests(unittest.TestCase):
    def test_arrival_is_not_release(self):
        a, b, c = map(fixture, "ABC")
        h = Timeline().append(a, 1).append(c, 3).append(b, 7)
        self.assertEqual(h.asof(1), a)
        self.assertEqual(h.asof(2), c)
        self.assertEqual(h.asof(3), b)
        self.assertEqual(h.published(date(2026, 2, 4), 2), a)
        self.assertEqual(h.published(date(2026, 2, 4), 3), b)
        self.assertEqual(h.published(date(2026, 2, 7), 3), c)
        self.assertIsNone(h.asof(0))
        self.assertIsNone(h.asof(3, "2025-12"))
        self.assertEqual(h.append(b, 8), h)
        after = h.notice(10).withdraw(11)
        self.assertEqual(after.asof(4), b)
        self.assertIsNone(after.asof(5))
        self.assertEqual(after.asof(2), c)
        with self.assertRaises(Fault):
            h.asof(5)
        with self.assertRaises(Fault):
            h.asof(1, allowed=False)
        with self.assertRaises(Fault):
            h.append(decode(b.raw.replace(b"42.00", b"43.00")), 8)

    def test_reference_for_each_cutoff(self):
        a, b, c = map(fixture, "ABC")
        h = Timeline().append(a, 0).append(b, 2).notice(5).append(c, 6).withdraw(7)
        self.assertEqual([h.asof(i) for i in range(6)], [None, a, b, b, c, None])
        self.assertEqual(h.asof(2), h.asof(3))
        with self.assertRaises(Fault):
            h.append(a, 1)
        tie = decode(c.raw.replace(b"02-05", b"02-03"))
        with self.assertRaises(Fault):
            Timeline().append(tie, 1).append(b, 2).published(date(2026, 2, 5), 2)

    def test_reachability_and_schema(self):
        a, b, c = map(fixture, "ABC")
        graph = Graph(
            {"dashboard": ("total",), "total": ("East", "West"), "region": ("East",)}
        )
        rows = {e.name: e for e in impact(a, b, graph)}
        self.assertEqual(rows["region"].delta, "2")
        self.assertTrue(rows["dashboard"].reachable)
        self.assertEqual(rows["dashboard"].status, "unchanged")
        self.assertEqual(rows["total"].after, "100")
        self.assertEqual(len(rows["total"].sources), 4)
        self.assertEqual(impact(b, c, graph)[0].delta, "3")
        self.assertEqual(
            impact(a, b, graph), impact(a, b, Graph(dict(reversed(list(graph.edges)))))
        )

    def test_graph_errors(self):
        a, b = fixture("A"), fixture("B")
        for g in (
            {"x": ("x",)},
            {"a": ("b",), "b": ("a",)},
            {"out": ("East", "East")},
            {"East": ("West",)},
            {"x": ()},
        ):
            with self.assertRaises(Fault):
                impact(a, b, Graph(g))
        with self.assertRaises(Fault):
            Graph({f"v{i}": ("East",) for i in range(10001)})
        g = Graph({"x": ("East", "unknown"), "y": ("x",)})
        self.assertTrue(all(e.status == "unresolved" for e in impact(a, b, g)))

    def test_missing_incompatible_and_suppression(self):
        a, b = fixture("A"), fixture("B")
        missing = decode(b.raw[: b.facts[1].start])
        by_name = {e.name: e for e in impact(a, missing)}
        self.assertEqual(by_name["EastReport"].delta, "2")
        self.assertEqual(by_name["Total"].status, "unresolved")
        for raw in (
            b.raw.replace(b"items", b"kg"),
            b.raw.replace(b"2026-01", b"2025-12"),
            b.raw.replace(b"revision", b"suppressed", 1),
        ):
            effects = impact(a, decode(raw))
            self.assertTrue(
                all(e.status == "unresolved" and e.delta is None for e in effects)
            )
        with self.assertRaises(Fault):
            impact(a, b, allowed=False)

    def test_rounding_and_overlap(self):
        b = fixture("B")
        changed = decode(b.raw.replace(b"42.00", b"42.49"))
        out = impact(fixture("A"), changed)[1]
        self.assertEqual(
            (out.status, out.delta, out.display_changed), ("changed", "0.49", False)
        )
        graph = Graph({"part": ("East",), "overlap": ("part", "East")})
        self.assertEqual(impact(fixture("A"), b, graph)[0].status, "unresolved")

    def test_rebuild_against_expected_pins_at_every_cutoff(self):
        a, b, c = map(fixture, "ABC")
        h = Timeline().append(a, 1).append(b, 2).notice(3).append(c, 4).withdraw(5)
        for i, key in enumerate((None, "A", "B", "B", "C", None)):
            current = h.asof(i)
            if key is None:
                self.assertIsNone(current)
                continue
            self.assertIsNotNone(current)
            if current is None:
                self.fail("lost snapshot")
            rebuilt = fixture(key)
            self.assertEqual(current, rebuilt)
            self.assertEqual(impact(a, current), impact(a, rebuilt))
