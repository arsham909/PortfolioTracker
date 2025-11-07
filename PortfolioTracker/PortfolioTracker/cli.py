import typer
from typing_extensions import Annotated
from typing import Optional, List
from rich import print
from enum import Enum

# from decimal import Decimal
from api import TickerDB
from output import (
    create_stock_layout,
    stock_lookup_output,
    ticker_traded,
    trade_deleted,
    ticker_show,
)

a = ["AAPL", "GOOG", "TSLA", "META"]


class Action(str, Enum):
    buy = "buy"
    sell = "sell"


app = typer.Typer(no_args_is_help=True)

date_format = "%Y-%m-%d"
ticker_api = TickerDB()


@app.command(name="add")
def add_symbol(symbol: str):
    """adding a new ticker to the portfolio but not transaction
    - to find the symbol first"""
    # find the symbol in yfinace was in the yahoo finance return the result
    print(ticker_api.add_symbol(symbol))


@app.command(name="lookup")
def lookup_symbol(symbol: str):
    """Look up a symbol or company name"""
    data = ticker_api.lookup(symbol)
    if isinstance(data, str):
        return print(data)
    stock_lookup_output(data)


@app.command(name="search")
def search_symbol(symbol: str):
    """search jsut the symbol and give information of that symbol"""
    data = ticker_api.search(symbol)
    if isinstance(data, str):
        return print(data)
    create_stock_layout(data)


@app.command(name="update")
def update_all_symbols(
    symbols: Annotated[
        List[str], typer.Argument(help="list of symbols want to update")
    ] = None,
):
    result = ticker_api.update_all_symbols(symbols)
    print(result)


@app.command(name="trade", help="<symbol> <cost> <shares> <buy/sell> <date>")
def trade_ticker(
    symbol: str,
    shares: str,
    cost: str,
    type: Annotated[Action, typer.Argument(help="buy/sell")],
    date: Annotated[str, typer.Argument(help="format year-month-day")] = None,
):
    """ticker that you traded"""
    user_trade = ticker_api.trade(symbol, cost, shares, type, date)
    if user_trade:
        ticker_traded(user_trade)


@app.command(name="edit", help="edit the trade")
def edit_ticker(
    id: int,
    columns: str,
    values: str,
):
    """edit the trade with row id"""


@app.command(name="delete")
def delete_ticker(
    id: Annotated[int, typer.Option(prompt=True, confirmation_prompt=True)],
):
    """Delete the row"""
    print(f"{id}")


@app.command(name="summery", help="summery of the porfolio")
def account_summery():
    """give a summery of the potfolio"""


@app.command(name="show")
def show(
    symbol: Annotated[str, typer.Argument(help="symbol to show ")],
    history: bool = typer.Option(False, "--history", "-h", help="history of symbol"),
):
    """show the symbol and history"""


@app.command(name="list")
def list_all():
    user = ticker_api.list_all_portfolio()
    ticker_show(user)


if __name__ == "__main__":
    app()
