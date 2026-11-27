"""Acceptance examples from the synthetic rate card."""
import pytest


BOUNDARIES = [
    pytest.param(3, "remote", "partner", 300, 120, False, id="before-waiver"),
    pytest.param(4, "remote", "partner", 400, 0, False, id="at-waiver"),
    pytest.param(5, "local", "partner", 500, 0, False, id="at-cap"),
    pytest.param(6, "local", "partner", 500, 0, True, id="above-cap"),
]

GRANTS = [
    pytest.param(True, 0, id="approved-grant"),
    pytest.param(False, 120, id="pending-grant"),
]

INVALID = [
    pytest.param(0, "local", "standard", "units must be positive", id="zero-units"),
    pytest.param(2, "north", "standard", "unknown region", id="bad-region"),
    pytest.param(2, "local", "trial", "unknown tier", id="bad-tier"),
]
