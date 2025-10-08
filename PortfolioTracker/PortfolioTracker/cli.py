import  typer
from typing_extensions import Annotated
from rich import print
from decimal import Decimal

app = typer.Typer(no_args_is_help=True)

@app.command(name='add')
def add_ticker(symbol: str, shares: str, cost: str):
    ''' adding a new tricker to the portfolio '''
    print({'symbol':symbol, 'shares':shares, 'cost':cost})

@app.command(name='trade')
def trade_ticker(symbol: str, shares: str, price: str, type: str):
    ''' traded a tricker  '''
    print({'symbol':symbol,'type':type, 'shares':shares, 'price':price})

@app.command(name='remove')
def remove_ticker(symbol: str,):
    ''' removing a tricker  '''
    print(symbol)

@app.command(name='edit')
def edit_ticker(symbol: str, field: str, value: str,):
    ''' editing a tricker  '''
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
