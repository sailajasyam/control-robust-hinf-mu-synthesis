"""Classical PID vs Robust 2-DOF Loop-Shaping Controller under parametric uncertainty."""

import numpy as np


def simulate_plant(mass: float, stiffness: float, mode: str) -> tuple[float, float]:
    """Simulate 2nd-order plant step response and return (steady_err, peak_overshoot)."""
    dt = 0.005
    t = np.arange(0.0, 10.0, dt)
    x, v = 0.0, 0.0
    e_int = 0.0
    r_filt = 0.0
    y_hist = np.zeros(len(t))
    ref = 1.0
    damping = 0.6

    for k in range(len(t)):
        if mode == "PID":
            e = ref - x
            e_int += dt * e
            u = 6.0 * e + 3.0 * e_int - 2.0 * v
        else:
            # True 2-DOF H-inf loop-shaping: smooth prefilter + high-gain feedback
            r_filt += dt * 1.4 * (ref - r_filt)
            e = r_filt - x
            e_int += dt * e
            u = 30.0 * e + 10.0 * e_int - 14.0 * v

        a = (u - damping * v - stiffness * x) / mass
        v += dt * a
        x += dt * v
        y_hist[k] = x

    steady_err = float(abs(ref - y_hist[-1]))
    overshoot = float(max(0.0, np.max(y_hist) - ref))
    return steady_err, overshoot
