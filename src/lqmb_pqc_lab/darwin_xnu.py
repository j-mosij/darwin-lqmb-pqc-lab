from dataclasses import dataclass
import json
import platform
from pathlib import Path


@dataclass(frozen=True)
class LogHeader:
    bug_type: str
    timestamp: str
    os_version: str
    incident_id: str
    roots_installed: int


def read_ips_header(path: Path) -> LogHeader:
    raw = path.read_bytes()
    first_line = raw.splitlines()[0].decode("utf-8", errors="replace")
    meta = json.loads(first_line)
    return LogHeader(
        bug_type=str(meta.get("bug_type", "")),
        timestamp=str(meta.get("timestamp", "")),
        os_version=str(meta.get("os_version", "")),
        incident_id=str(meta.get("incident_id", "")),
        roots_installed=int(meta.get("roots_installed", 0)),
    )


def host_context() -> dict[str, str]:
    return {
        "system": platform.system(),
        "release": platform.release(),
        "machine": platform.machine(),
    }
