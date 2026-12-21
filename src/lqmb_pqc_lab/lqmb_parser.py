from pathlib import Path


def extract_lqmb_payload(path: Path, magic: bytes = b"LQMB") -> bytes:
    data = path.read_bytes()
    idx = data.find(magic)
    if idx == -1:
        raise ValueError(f"{magic!r} magic tag not found in {path}")
    return data[idx + len(magic) :]
