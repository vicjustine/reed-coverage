import pytest

from reed_policy import Quote, quote
from tests.cases import BOUNDARIES, GRANTS, INVALID


def test_local_standard():
    assert quote(2, "local", "standard") == Quote(100, 0, False)


def test_remote_small_partner():
    assert quote(2, "remote", "partner") == Quote(200, 120, False)


def test_remote_large_partner():
    assert quote(6, "remote", "partner") == Quote(500, 0, True)
