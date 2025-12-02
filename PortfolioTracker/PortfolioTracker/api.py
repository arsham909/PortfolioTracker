from dataclasses import dataclass, asdict, field
from typing import List
from fetch import symbol_fetch, lookup_symbol
from connect_duckdb import DuckdbManager
from pydantic import ValidationError

# from output import print_func
from models import (
    UserInputModel,
    UserdeleteModel,
    SymbolModel,
    PricingModel,
    AccountModel,
    DividendModel,
    PortfolioModel,
    FinancialsModel,
)
import pandas as pd


@dataclass
class Ticker:
    """Ticker class for making the ticker"""

    symbol: str = None
    shares: str = None
    cost: str = None
    type: str = field(default="buy")
    date_created: str = None
    date_traded: str = None
    id: int = None

    def to_dict(self):
        return asdict(self)

    def to_tuple(self):
        return tuple(v for k, v in asdict(self).items() if k != "id")

    def provide_fields(self):
        data = {k: v for k, v in asdict(self).items() if k != "id" and v is not None}
        col = tuple(data.keys())
        val = tuple(data.values())
        return col, val


class SymbolIsMissing(Exception):
    pass


class SymbolNotAdded(Exception):
    pass


class SharesIsMissing(Exception):
    pass


class CostIsMissing(Exception):
    pass


class IdIsMissing(Exception):
    pass


class NoOutput(Exception):
    pass


class ColumnsWrong(Exception):
    pass


class TableWrong(Exception):
    pass


tables = ("portfolio",)
portfl_clmn = ("symbol", "shares", "cost", "type", "date_created", "date_traded")
a = ["AAPL", "GOOG", "TSLA", "META"]


def val_tbl_clm(first: list, second: list):
    """check if all the columns and table is correct from user data"""
    # print(set(second), set(first))
    return set(second).issubset(set(first))


class TickerDB:
    a = ["GOOG", "TSLA", "META"]
    acc = ["TFSA", "FHSA"]
    maps = {
        "symbols": "SymbolModel",
        "pricing": "PricingModel",
        "financials": "FinancialsModel",
        "dividends": "DividendModel",
        "portfolio": "PortfolioModel",
    }

    def __init__(self):
        # self._db = DB()
        self._db = DuckdbManager()
        self._symbols = self.get_added_symbol()
        print(self._symbols)

    def get_added_symbol(self) -> List:
        """get all the symbol added in symbol table"""
        return self._db.get_all_symbols()

    def lookup(self, query: str):
        if not query:
            raise SymbolIsMissing
        try:
            data = lookup_symbol(query)
            return data
        except Exception:
            return "Can't find the symbol or query"

    def search(self, symbol: str):
        if not symbol:
            raise SymbolIsMissing
        try:
            return symbol_fetch(symbol)
        except Exception:
            return f"Symbol {symbol} not found."

    def add_symbol(self, symbol: str):
        """get the symbol from user to add to account"""
        if symbol.upper() in self._symbols:
            return f"Symbol: {symbol} is added. "
        try:
            result = symbol_fetch(symbol)
            symbol_model = SymbolModel(**result)
            pricing_model = PricingModel(**result)
            financial_model = FinancialsModel(**result)
            dividend_model = DividendModel(**result)
        except Exception:
            return f"Symbol {symbol} not found"
        else:
            self._db.add_symbol("symbols", symbol_model)
            self._db.add_symbol("pricing", pricing_model)
            self._db.add_symbol("financials", financial_model)
            self._db.add_symbol("dividends", dividend_model)
        return f"Symbol: {symbol} added."

    def update_all_symbols(self, symbols: List = None):
        if symbols:
            symbols = [i.upper() for i in symbols]
            if missing_symbols := set(symbols) - set(self._symbols):
                missing_symbols = ", ".join(missing_symbols)
                return f"({missing_symbols}) not added!"
        symbols = self._symbols
        for symbol in symbols:
            result = symbol_fetch(symbol)
            self._db.update_symbol("symbols", SymbolModel(**result))
            self._db.update_symbol("pricing", PricingModel(**result))
            self._db.update_symbol("financials", FinancialsModel(**result))
            self._db.update_symbol("dividends", DividendModel(**result))
        symbols = ", ".join(symbols)
        return f"All symbols ({symbols}) updated!"

    def trade(self, symbol: str, cost: str, shares: str, type: str, date: str = None):
        """user trade will be evaluat first in models and save in databse"""
        if symbol.upper() not in self._symbols:
            raise SymbolNotAdded
        try:
            user_trade = UserInputModel(
                symbol=symbol, cost=cost, shares=shares, type=type,
                date_traded=date)
        except ValidationError:
            print(f"Invalid date format '{date}'. Expected format: YYYY-MM-DD")
        else:
            self._db.insert_trade(user_trade)
            return user_trade.model_dump()
        print("Failed to add the trade")

    def list_all_portfolio(self):
        """fetchall  of the datas from portfolio table"""
        user = self._db.fetch_all_from_portfolio()
        return user

    def fetch_company_summery(self):
        """ fetch comapny/stcok summery """
        company = self._db.fetch_company_summery()
        return company

    

    def read(
        self,
        id: int = None,
        columns: tuple = portfl_clmn,
        table: tuple = ("portfolio",),
    ):
        """fetch row by id and differnet columns, table and validate them"""

        if id is None:
            raise IdIsMissing
        if not val_tbl_clm(portfl_clmn, columns):
            raise ColumnsWrong
        if not val_tbl_clm(tables, table):
            raise TableWrong
        else:
            a = ", ".join(columns)
            row = self._db.read(id, a, table[0])
            return row

    def edit(
        self, id: int, columns: tuple, ticker: tuple, table: tuple = ("portfolio",)
    ):

        if not val_tbl_clm(portfl_clmn, columns):
            raise ColumnsWrong
        if id is None:
            raise IdIsMissing
        if not val_tbl_clm(tables, table):
            raise TableWrong
        else:
            self._db.update(id, columns, ticker=ticker, table=table[0])
            return True

    def delete(self, id, symbol: str):
        row = UserdeleteModel(symbol=symbol, id=id)
        if row:
            data = self._db.delete(row.id, row.symbol)
            return data

    def __str__(self):
        return f"{self._symbols}"


d = TickerDB()
d.fetch_company_summery()
# d.add_symbol('AMZN')
# print(d.list_all_portfolio())
