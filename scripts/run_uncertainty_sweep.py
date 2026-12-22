"""Evaluate PID vs Robust Controller across +/-40% plant mass & stiffness variations."""

import os
import sys
import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from robust_ctrl import simulate_plant


def main() -> None:
    masses = np.linspace(0.6, 1.4, 9)
    pid_os, rob_os = [], []
    for m in masses:
        _, os_p = simulate_plant(m, 2.0 * (2.0 - m), "PID")
        _, os_r = simulate_plant(m, 2.0 * (2.0 - m), "ROBUST")
        pid_os.append(os_p * 100.0)
        rob_os.append(os_r * 100.0)

    plt.figure(figsize=(7, 4))
    plt.plot(masses, pid_os, "r--o", label="Classical PID Overshoot (%)")
    plt.plot(masses, rob_os, "b-s", label="Robust Loop-Shaping Overshoot (%)")
    plt.xlabel("Plant Mass (kg)")
    plt.ylabel("Overshoot (%)")
    plt.title("Robust Performance across +/-40% Parametric Uncertainty")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
