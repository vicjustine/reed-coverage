import pytest

from reed_policy import Quote, quote
from tests.cases import BOUNDARIES, GRANTS, INVALID


def test_local_standard():
    assert quote(2, "local", "standard") == Quote(100, 0, False)


def test_remote_small_partner():
    assert quote(2, "remote", "partner") == Quote(200, 120, False)


def test_remote_large_partner():
    assert quote(6, "remote", "partner") == Quote(500, 0, True)

""" Failing case"""
@pytest.mark.parametrize("units,region,tier,credit,fee,capped", BOUNDARIES)
def test_quote_boundary(units, region, tier, credit, fee, capped):
    assert quote(units, region, tier) == Quote(credit, fee, capped)

@pytest.mark.parametrize("approved,fee", GRANTS)
def test_grant_fee(approved,fee): 
    assert quote(2, "remote", "grant", approved ) == Quote(300, fee, False)

@pytest.mark.parametrize("units,region,tier,message", INVALID)
def test_rejects_invalid_input(units, region, tier, message): 
    with pytest.raises(ValueError, match=message):
        quote(units, region, tier)