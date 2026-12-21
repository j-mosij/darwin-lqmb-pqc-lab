# darwin-lqmb-pqc-lab

LQMB parser, Darwin/XNU metadata, ML-KEM seal, and Qiskit/QuTiP plots.

PQC telemetry integrity and quantum simulation stay modular rather than fused into a single kernel.

## Layout

```
darwin-lqmb-pqc-lab/
├── README.md
├── pyproject.toml
├── .gitignore
├── scripts/
│   └── bootstrap_repo.sh
└── src/lqmb_pqc_lab/
    ├── __init__.py
    ├── darwin_xnu.py
    ├── lqmb_parser.py
    ├── plots.py
    ├── pqc_mlkem.py
    └── quantum_viz.py
```

## Dependencies

numpy, matplotlib, qiskit[visualization], qutip. Add liboqs-python if your Python/C toolchain matches a supported liboqs wheel.
