# darwin-lqmb-pqc-lab

LQMB parser, Darwin/XNU metadata, ML-KEM seal, and Qiskit/QuTiP plots.

PQC telemetry integrity and quantum simulation stay modular rather than fused into a single kernel.

**License:** [CC BY-NC-ND 4.0](LICENSE)  
**Notice / Terms:** [NOTICE](NOTICE)  
**Security:** [SECURITY.md](SECURITY.md)  
**Contributing:** [CONTRIBUTING.md](CONTRIBUTING.md)

## Important — Forking & Sharing Rules

This repository is protected by **CC BY-NC-ND 4.0** plus project-specific terms in [NOTICE](NOTICE):

- **Attribution required** on any public use or fork.
- **NoDerivatives** — modified versions may not be publicly distributed.
- **NonCommercial** — commercial use requires prior written permission.
- **No transfer of ownership** by forking.
- Real `.ips` logs, private keys, live attestation data, and secrets must **never** be committed or shared in forks.

Violation may result in DMCA notices and other remedies.

## Layout

```
darwin-lqmb-pqc-lab/
├── README.md
├── LICENSE
├── NOTICE
├── SECURITY.md
├── CONTRIBUTING.md
├── CODEOWNERS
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
- See [SECURITY.md](SECURITY.md) for vulnerability reporting and [NOTICE](NOTICE) for sharing rules.
