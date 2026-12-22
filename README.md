# Robust H-Infinity & Loop-Shaping Control under Uncertainty

A pure-Python (**NumPy + Matplotlib**) benchmark comparing **Classical PID** against a **2-DOF Robust $H_\infty$-inspired Loop-Shaping Controller** when plant mass and stiffness vary by **$\pm 40\%$**.

---

## 1. Module & I/O Specification

| Module | File | Method / Formulation | Inputs (`in`) | Outputs (`out`) |
| :--- | :--- | :--- | :--- | :--- |
| **Robust Controller** | `robust_ctrl/controller.py` | 2-DOF $H_\infty$ loop-shaping + prefilter | Reference $r$, output $y$, state | Control $u$ |
| **Uncertainty Sweep** | `scripts/run_uncertainty_sweep.py` | $\pm 40\%$ mass & stiffness Monte Carlo sweep | Plant family $(m, k)$ | Worst-case overshoot & error |
| **Unit Tests** | `tests/test_robust.py` | Robust controller beats PID across $\pm 40\%$ | — | `unittest` pass/fail |

---

## 2. Run & Test Commands

```bash
pip install -r requirements.txt
python scripts/run_uncertainty_sweep.py
python -m unittest discover -s tests -v
```

## License
MIT License — **Sailaja Kolluru** ([@sailajasyam](https://github.com/sailajasyam)).
