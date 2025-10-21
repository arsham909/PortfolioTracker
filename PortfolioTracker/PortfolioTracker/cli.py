import typer
from typing_extensions import Annotated
from rich import print
# from decimal import Decimal
from api import TickerDB
import rich
import rich.box
from rich.table import Table
from io import StringIO
from output import create_stock_layout

app = typer.Typer(no_args_is_help=True)


@app.command(name='add')
def add_symbol(symbol: str):
    ''' adding a new ticker to the portfolio but not transaction
    - to find the symbol first   '''
    # find the symbol in yfinace was in the yahoo finance return the result
    print({'symbol': symbol})


@app.command(name='lookup')
def lookup_symbol(symbol: str):
    ''' Look up a symbol or company name '''
    tr = TickerDB()
    data = tr.lookup(symbol)
    table = Table(box=rich.box.SIMPLE_HEAVY)
    table.add_column("Symbol")
    table.add_column("Exchange")
    table.add_column("Shortname")
    table.add_column("Market price")
    table.add_column("Industry")
    table.add_column("Type")
    for row in data.itertuples():
        table.add_row(str(row.Index), str(row.exchange), str(row.shortName),
                      str(round(row.regularMarketPrice, 2)),
                      str(row.industryName), str(row.quoteType))
    out = StringIO()
    rich.print(table, file=out)
    print(out.getvalue())


@app.command(name='search')
def search_symbol(symbol: str):
    tr = TickerDB()
    data = tr.search(symbol)
    create_stock_layout(data)


@app.command(name='trade')
def trade_ticker(symbol: str, shares: str, price: str, type: str):
    ''' traded a ticker  '''
    a = ['AAPL', 'GOOG', 'TSLA', 'META']
    if symbol.upper() in a:
        print('yes')
    print({'symbol': symbol, 'type': type, 'shares': shares, 'price': price})


@app.command(name='remove')
def remove_ticker(symbol: str,):
    ''' removing a ticker  '''
    print(symbol)


@app.command(name='edit')
def edit_ticker(symbol: str, field: str, value: str,):
    ''' editing a ticker  '''
    print({'symbol': symbol, 'field': field, 'value': value})


@app.command(name='import')
def import_porfolio(file: str):
    ''' import your csv file '''
    pass


@app.command(name='view')
def view(view: Annotated[str, typer.Argument()] = 'all'):
    ''' view all or specific tricker  '''
    if view == "all":
        print('hi')
    else:
        print('bye')


@app.command(name='update')
def update():
    ''' fetch the latest data from the market'''
    pass


if __name__ == '__main__':
    app()
