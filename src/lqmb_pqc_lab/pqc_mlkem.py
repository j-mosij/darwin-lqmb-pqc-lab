import hashlib
import hmac
import json
from pathlib import Path

try:
    import oqs  # type: ignore
except ImportError:  # pragma: no cover
    oqs = None


def seal_payload_mlkem(payload: bytes, kem_alg: str = "ML-KEM-768") -> dict[str, object]:
    digest_hex = hashlib.sha256(payload).hexdigest()

    if oqs is not None and kem_alg in oqs.get_enabled_kem_mechanisms():
        with oqs.KeyEncapsulation(kem_alg) as kem:
            public_key = kem.generate_keypair()
            ciphertext, shared_secret = kem.encap_secret(public_key)
        tag = hmac.new(shared_secret, payload, hashlib.sha256).hexdigest()
        return {
            "mode": "liboqs-mlkem",
            "algorithm": kem_alg,
            "sha256": digest_hex,
            "hmac_sha256": tag,
            "public_key_bytes": len(public_key),
            "ciphertext_bytes": len(ciphertext),
        }

    return {
        "mode": "digest-only-fallback",
        "algorithm": kem_alg,
        "sha256": digest_hex,
    }


def write_attestation(path: Path, record: dict[str, object]) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    return path
