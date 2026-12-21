# darwin-lqmb-pqc-lab

LQMB parser, Darwin/XNU metadata, ML-KEM seal, and Qiskit/QuTiP plots.

PQC telemetry integrity and quantum simulation stay modular rather than fused into a single kernel.

**License:** [CC BY-NC-ND 4.0](LICENSE)  
**Security:** See [SECURITY.md](SECURITY.md)

## Layout

```
darwin-lqmb-pqc-lab/
├── README.md
├── LICENSE
├── SECURITY.md
├── pyproject.toml
├── .gitignore
├── .github/
│   └── dependabot.yml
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

Core: `numpy`, `matplotlib`, `qiskit[visualization]`, `qutip`  
Optional: `liboqs-python` (only if your Python/C toolchain matches a supported liboqs wheel)

Install into an isolated virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate   # or .venv\Scripts\activate on Windows
pip install -e .
# optional PQC path:
pip install liboqs-python
```

## Security Notes

- Treat untrusted `.ips` files carefully; parse in isolated environments.
- Attestation and plot outputs can contain derived metadata — do not publish them carelessly.
- This is research code, not a FIPS-validated crypto module.
- See [SECURITY.md](SECURITY.md) for vulnerability reporting.
