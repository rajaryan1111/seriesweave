import hashlib
import json


class Stop(ValueError):
    """Safe public request error."""


def canon(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def sha(value):
    return hashlib.sha256(canon(value).encode()).hexdigest()
