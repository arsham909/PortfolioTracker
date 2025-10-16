# tests/test_ticker.py
from ..api import Ticker

def test_to_dict_contains_all_fields():
    t = Ticker(symbol="AAPL", shares="10", cost="150")
    d = t.to_dict()
    assert d["symbol"] == "AAPL"
    assert "id" in d

def test_to_tuple_excludes_id():
    t = Ticker(symbol="AAPL", shares="10", cost="150", id=5)
    tup = t.to_tuple()
    assert 5 not in tup
    assert len(tup) == 6  # excluding id

def test_provide_fields_returns_only_non_none():
    t = Ticker(symbol="AAPL", cost="150")
    cols, vals = t.provide_fields()
    assert cols == ("symbol", "cost", "type")
    assert vals == ("AAPL", "150", 'buy')
    
    

def test_to_dict_and_to_tuple():
    t = Ticker(symbol="AAPL", shares="10", cost="150")
    d = t.to_dict()
    assert d["symbol"] == "AAPL"
    tup = t.to_tuple()
    assert "AAPL" in tup
    assert d["id"] == None



