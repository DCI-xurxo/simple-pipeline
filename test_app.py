import pytest
from app import greet

def test_greet_trims_and_title_cases():
    assert greet("   aLiCe  ") == "Hello, Alice!"

def test_greet_rejects_empty():
    import pytest
    with pytest.raises(ValueError):
        greet("   ")

def test_greet_rejects_none():
    with pytest.raises(ValueError):
        greet(None)
