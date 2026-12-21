from pathlib import Path
import math
import matplotlib.pyplot as plt
import numpy as np
from qiskit import QuantumCircuit
import qutip as qt


def render_qiskit_entropy_circuit(entropy_bits: float, out_path: Path) -> Path:
    theta = (entropy_bits / 8.0) * math.pi
    qc = QuantumCircuit(1, 1)
    qc.h(0)
    qc.rz(theta, 0)
    qc.measure(0, 0)

    fig = qc.draw(output="mpl")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=180, bbox_inches="tight")
    plt.close(fig)
    return out_path


def render_qutip_bloch(entropy_bits: float, out_path: Path) -> Path:
    theta = (entropy_bits / 8.0) * math.pi
    state = (qt.basis(2, 0) + np.exp(1j * theta) * qt.basis(2, 1)).unit()

    fig = plt.figure(figsize=(5, 5))
    sphere = qt.Bloch(fig=fig)
    sphere.add_states(state)
    sphere.render()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=180, bbox_inches="tight")
    plt.close(fig)
    return out_path
