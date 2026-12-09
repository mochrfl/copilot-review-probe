from app.calc import bagi
import pytest

def test_bagi(): assert bagi(6,3)==2

def test_nol(): 
    with pytest.raises(ValueError): bagi(1,0)
