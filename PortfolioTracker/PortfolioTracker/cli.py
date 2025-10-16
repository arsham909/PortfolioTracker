import  typer
from typing_extensions import Annotated
from rich import print
from decimal import Decimal
from PortfolioTracker.PortfolioTracker.api import Ticker, TickerDB
import rich
import rich.box
from rich.table import Table
from io import StringIO

app = typer.Typer(no_args_is_help=True)

@app.command(name='add')
def add_symbol(symbol: str):
    ''' adding a new ticker to the portfolio but not transaction - to find the symbol first   '''
    # find the symbol in yfinace and if it was in the yahooo finance return the result of it
    print({'symbol':symbol})
    
@app.command(name='search')
def search_symbol(symbol:str):
    tr = TickerDB()
    tr.search(Ticker(symbol))
    table = Table(box=rich.box.ASCII2)
    table.add_column("ID")
    table.add_column("state")
    table.add_column("owner")
    table.add_column("summary")
    
    out = StringIO()
    rich.print(table, file=out)
    print(out.getvalue())

@app.command(name='trade')
def trade_ticker(symbol: str, shares: str, price: str, type: str):
    ''' traded a ticker  '''
    print({'symbol':symbol,'type':type, 'shares':shares, 'price':price})

@app.command(name='remove')
def remove_ticker(symbol: str,):
    ''' removing a ticker  '''
    print(symbol)

@app.command(name='edit')
def edit_ticker(symbol: str, field: str, value: str,):
    ''' editing a ticker  '''
    print({'symbol':symbol,'field': field, 'value': value })
    
app.command(name='import')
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
