import os
from typing import Iterable, List


def list_files(root: str) -> List[str]:
    paths: List[str] = []
    for dirpath, _, filenames in os.walk(root):
        for name in filenames:
            paths.append(os.path.join(dirpath, name))
    return sorted(paths)


def find_first_by_ext(paths: Iterable[str], exts: Iterable[str], name_contains: Iterable[str] = ("",)) -> str:
    exts = tuple(e.lower() for e in exts)
    tokens = [t.lower() for t in name_contains if t]
    for path in paths:
        base = os.path.basename(path).lower()
        if exts and not base.endswith(exts):
            continue
        if tokens and not any(t in base for t in tokens):
            continue
        return path
    return ""
