# tests/conftest.py
import pytest
import sqlite3
from ..api import TickerDB, Ticker

@pytest.fixture
def sample_ticker():
    return Ticker(symbol="AAPL", shares="10", cost="150")

@pytest.fixture
def ticker_db(mocker):
    """TickerDB with mocked DB object for unit testing."""
    db = TickerDB()
    mock = mocker.MagicMock()
    db._db = mock
    return db

@pytest.fixture
def sqlite_db(tmp_path):
    """A temporary SQLite DB for integration tests."""
    db_path = tmp_path / "test.db"
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE portfolio (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            symbol TEXT,
            shares TEXT,
            cost TEXT,
            type TEXT,
            date_created TEXT,
            date_traded TEXT
        )
    """)
    conn.commit()
    yield conn
    conn.close()
