"""Unit tests comparing Robust Loop-Shaping vs Classical PID under uncertainty."""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from robust_ctrl import simulate_plant


class TestRobustControl(unittest.TestCase):
    def test_robust_outperforms_pid_under_uncertainty(self) -> None:
        for m, k in ((0.6, 2.8), (1.4, 1.2)):
            err_pid, os_pid = simulate_plant(m, k, "PID")
            err_rob, os_rob = simulate_plant(m, k, "ROBUST")
            self.assertLess(err_rob, 0.02)
            self.assertLess(os_rob, 0.05)
            self.assertLess(err_rob, err_pid + 1e-6)


if __name__ == "__main__":
    unittest.main()
