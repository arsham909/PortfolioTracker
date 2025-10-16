# tests/test_tickerdb_unit.py
import pytest
from ..api import (
    TickerDB, Ticker,
    SymbolIsMissing, CostIsMissing, SharesIsMissing,
    IdIsMissing, ColumnsWrong, TableWrong,
)

def test_create_success(ticker_db, sample_ticker):
    ticker_db._db.insert.return_value = True
    result = ticker_db.create(sample_ticker)
    ticker_db._db.insert.assert_called_once()
    assert result is None  # prints 'added'

def test_create_raises_missing_symbol(ticker_db):
    with pytest.raises(SymbolIsMissing):
        ticker_db.create(Ticker(shares="10", cost="150"))

def test_create_raises_missing_cost(ticker_db):
    with pytest.raises(CostIsMissing):
        ticker_db.create(Ticker(symbol="AAPL", shares="10"))

def test_create_raises_missing_shares(ticker_db):
    with pytest.raises(SharesIsMissing):
        ticker_db.create(Ticker(symbol="AAPL", cost="150"))

def test_read_success(ticker_db):
    ticker_db._db.read.return_value = ("AAPL", "10", "150")
    result = ticker_db.read(1)
    assert isinstance(result, tuple)

def test_read_raises_invalid_columns(ticker_db):
    with pytest.raises(ColumnsWrong):
        ticker_db.read(1, columns=("wrong_col",))

def test_read_raises_invalid_table(ticker_db):
    with pytest.raises(TableWrong):
        ticker_db.read(1, table=("bad_table",))

def test_edit_success(ticker_db):
    ticker_db._db.update.return_value = True
    result = ticker_db.edit(1, ("symbol", "cost"), ("AAPL", "150"))
    ticker_db._db.update.assert_called_once()
    assert result is True

def test_edit_raises_invalid_columns(ticker_db):
    with pytest.raises(ColumnsWrong):
        ticker_db.edit(1, ("wrong_col",), ("AAPL",))

def test_edit_raises_missing_id(ticker_db):
    with pytest.raises(IdIsMissing):
        ticker_db.edit(None, ("symbol",), ("AAPL",))

def test_delete_success(ticker_db):
    ticker_db._db.delete.return_value = True
    result = ticker_db.delete(1)
    ticker_db._db.delete.assert_called_once_with(1, "portfolio")
    assert result == "deleted"

def test_delete_raises_missing_id(ticker_db):
    with pytest.raises(IdIsMissing):
        ticker_db.delete(None)

def test_delete_raises_invalid_table(ticker_db):
    with pytest.raises(TableWrong):
        ticker_db.delete(1, table=("invalid",))
