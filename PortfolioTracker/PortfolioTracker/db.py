import sqlite3

DATABASE_NAME = 'test.db'


class DB:
    def __init__(self):
        try:
            self.conn = sqlite3.connect(DATABASE_NAME)
            self.conn.row_factory = sqlite3.Row
            self.cursor = self.conn.cursor()
            self.create_table()
        except sqlite3.Error as e:
            print(f"error has occurred {e}")

    def creat_symbols_table(self):
        '''' create symbols list table to save the symbols data '''
        self.cursor.execute(''' CREATE TABLE IF NOT EXISTS symbols
                            (
                                id INTEGER PRIMARY KEY,
                                symbol TEXT,
                                industry TEXT,
                                sector TEXT,
                                shortName TEXT,
                                previousClose TEXT,
                                open TEXT,
                                beta TEXT,
                                volume TEXT,
                                averageVolume TEXT,
                                marketCap   TEXT,
                                fiftyTwoWeekLow TEXT,
                                fiftyTwoWeekHigh TEXT,
                                dividendRate TEXT,
                                dividendYield TEXT,
                                payoutRatio TEXT,
                                exDividendDate  TEXT,
                                trailingPE TEXT,
                                trailingEps TEXT,
                                enterpriseToRevenue TEXT,
                                priceToBook TEXT,
                                priceToSalesTrailing12Months TEXT,
                            )''')

    def create_accounts(self):
        ''' create accounts  table '''

        self.cursor.execute(''' CREATE TABLE IF NOT EXISTS accounts
            (
                id INTEGER PRIMARY KEY,
                name TEXT,
                holdings INTEGER,
                total TEXT,
                return TEXT
            )''')

    def create_table(self):
        ''' create portfolio table '''
        self.cursor.execute(''' CREATE TABLE IF NOT EXISTS portfolio
            (
                id INTEGER PRIMARY KEY,
                symbol TEXT,
                shares TEXT,
                cost TEXT,
                type TEXT,
                date_traded TEXT
            )''')

    def insert_ticker(
        self,
        columns: tuple,
        ticker: tuple,
        table: str = 'portfolio'
    ):

        ''' inserting a row in DB'''
        plc = ', '.join(['?' for _ in ticker])
        sql = f''' INSERT INTO {table} {columns} VALUES ({plc}) '''
        self.cursor.execute(sql, ticker)
        self.conn.commit()
        return True

    def drop(self, table: str = 'portfolio'):
        self.cursor.execute(f''' DROP TABLE {table} ''')

    def delete(self, id: int, table: str = 'portfolio'):
        self.cursor.execute(f''' DELETE FROM {table} WHERE id = ?''', (id, ))
        self.conn.commit()
        return True

    def update(self,
               id: int,
               columns: tuple,
               ticker: tuple,
               table: str = 'portfolio'):

        ''' for updating a row in database '''
        set_clause = ', '.join([f"{col} = ?" for col in columns])
        print(set_clause)
        print(ticker)
        sql = f''' UPDATE {table} SET {set_clause} WHERE id = ?'''
        print(repr(sql))
        self.cursor.execute(sql, (*ticker, id, ))
        self.conn.commit()
        return True

    def read(self, id: int, columns: str, table: str = 'portfolio'):
        '''' for reading a row of DB'''

        sql = f''' SELECT {columns}  FROM {table} WHERE id = ? '''
        a = self.cursor.execute(sql, (id,))
        return a.fetchone()

    def read_all(self, symbol: str, table: str = 'portfolio'):
        sql = f''' SELECT * FROM {table} WHERE symbol = ?'''
        return self.cursor.execute(sql, (symbol,)).fetchall()


if __name__ == "__main__":
    DB()
