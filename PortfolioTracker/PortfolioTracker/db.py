import sqlite3

DATABASE_NAME = 'test.db'


class DB:
    def __init__(self):
        try:
            self.conn = sqlite3.connect(DATABASE_NAME)
            self.conn.row_factory = sqlite3.Row
            self.cursor = self.conn.cursor()
            self.create()
        except sqlite3.Error as e:
            print(f"error has occurred {e}")

    def create(self):
        ''' create portfolio table '''
        self.cursor.execute(''' CREATE TABLE IF NOT EXISTS portfolio
            (
                id INTEGER PRIMARY KEY,
                symbol TEXT,
                shares TEXT,
                cost TEXT,
                type TEXT,
                date_created TEXT,
                date_traded TEXT
            )''')

    def insert(self,
               columns: tuple,
               ticker: tuple,
               placeholder: tuple,
               table: str = 'portfolio'):

        ''' inserting a row in DB'''
        sql = f''' INSERT INTO {table} {columns} VALUES ({placeholder}) '''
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


# a = DB()
# columns = ('symbol', 'shares', 'cost', 'type', 'date_created', 'date_traded')
# test = ', '.join(columns)
# tikcers = ('AAPL', '200', '100', "BUY", "10/20/2025", "10/20/2025", )
# placecholders = ', '.join(["?" for _ in columns])
# # print(placecholders)
# # a.insert(columns, placeholder=placecholders, ticker=tikcers)
# # a.update(36, columns, placeholder=placecholders, ticker=tikcers)
# s=a.read(3, columns=test)
# for i in s:
#     print(i)


if __name__ == "__main__":
    DB()
