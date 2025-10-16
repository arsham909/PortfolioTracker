from dataclasses import dataclass, asdict, field
from .db import DB
from .fetch import find_symbol


@dataclass
class Ticker:
    '''Ticker class for making the ticker'''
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
        return tuple(v for k, v in asdict(self).items() if k != 'id')

    def provide_fields(self):
        data = {k: v for k, v in asdict(self).items()
                if k != 'id' and v is not None}
        col = tuple(data.keys())
        val = tuple(data.values())
        return col, val


class SymbolIsMissing(Exception):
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


tables = ('portfolio',)
portfl_clmn = ('symbol', 'shares', 'cost',
               'type', 'date_created', 'date_traded')


def val_tbl_clm(first: list, second: list):
    ''' check if all the columns and table is correct from user data'''
    # print(set(second), set(first))
    return set(second).issubset(set(first))


class TickerDB():
    def __init__(self):
        self._db = DB()

    def search(self, ticker: Ticker):
        if not ticker.symbol:
            raise SymbolIsMissing
        try:
            return find_symbol(ticker.symbol)
        except Exception:
            print(f'Symbol {ticker.symbol} not found.')

    def create(self, ticker: Ticker):
        if not ticker.symbol:
            raise SymbolIsMissing
        elif not ticker.cost:
            raise CostIsMissing
        elif not ticker.shares:
            raise SharesIsMissing
        else:
            self._db.insert(ticker.to_tuple())
            return print('added')

    def list_all(self, symbol: str, table: tuple = ('portfolio',)):
        ''' fetchall  of the datas from table '''
        if val_tbl_clm(tables, table):
            self.a = self._db.read_all(symbol, table[0])
        else:
            self.a = self._db.read_all(symbol)
        return self.a

    def read(
        self,
        id: int = None,
        columns: tuple = portfl_clmn,
        table: tuple = ('portfolio', )
    ):
        ''' fetch row by id and differnet columns, table and validate them'''

        if id is None:
            raise IdIsMissing
        if not val_tbl_clm(portfl_clmn, columns):
            raise ColumnsWrong
        if not val_tbl_clm(tables, table):
            raise TableWrong
        else:
            a = ', '.join(columns)
            row = self._db.read(id, a, table[0])
            return row

    def edit(
        self,
        id: int,
        columns: tuple,
        ticker: tuple,
        table: tuple = ('portfolio',)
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

    def delete(self, id, table: tuple = ('portfolio',)):
        if id is None:
            raise IdIsMissing
        if not val_tbl_clm(tables, table):
            raise TableWrong
        else:
            if self._db.delete(id, table[0]):
                return 'deleted'

    def __str__(self):
        return f'{self.a}'

# d = Ticker('AAPL')
# c = TickerDB()
# e = c.search(d)
# if  e:
#     print(e)
