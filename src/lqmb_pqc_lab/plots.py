from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np


def shannon_entropy_bits(payload: bytes) -> float:
    if not payload:
        return 0.0
    arr = np.frombuffer(payload, dtype=np.uint8)
    counts = np.bincount(arr, minlength=256)
    probs = counts[counts > 0] / arr.size
    return float(-(probs * np.log2(probs)).sum())


def save_byte_map(payload: bytes, out_path: Path, stride: int = 32) -> Path:
    arr = np.frombuffer(payload, dtype=np.uint8)
    rows = max(1, arr.size // stride)
    grid = arr[: rows * stride].reshape(rows, stride)

    fig, (ax_hist, ax_map) = plt.subplots(
        2, 1, figsize=(11, 7), gridspec_kw={"height_ratios": [1, 2.5]}
    )
    ax_hist.hist(arr, bins=64, range=(0, 255))
    ax_hist.set_title(
        f"LQMB Byte Distribution (n={arr.size}, H={shannon_entropy_bits(payload):.2f} bits/B)"
    )
    ax_hist.set_xlabel("uint8 value")
    ax_hist.set_ylabel("count")

    im = ax_map.imshow(grid, aspect="auto", interpolation="nearest", cmap="viridis")
    ax_map.set_title(f"Aligned Byte Map (stride={stride}, rows={rows})")
    ax_map.set_xlabel("byte offset")
    ax_map.set_ylabel("record index")
    fig.colorbar(im, ax=ax_map, label="uint8")

    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=180)
    plt.close(fig)
    return out_path
