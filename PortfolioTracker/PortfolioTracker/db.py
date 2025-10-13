import sqlite3
import os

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
    
    def insert(self, columns:tuple, placeholder:tuple, ticker:tuple, table:str = 'portfolio'):
        sql = f''' INSERT INTO {table} {columns} VALUES {placeholder} '''
        self.cursor.execute(sql , ticker)
        self.conn.commit()
        return True
        
    def drop(self, table: str= 'portfolio'):
        self.cursor.execute(f''' DROP TABLE {table} ''')
    
    def update(self, id: int, columns:tuple, placeholder:tuple, ticker:tuple, table:str = 'portfolio'):
        sql = f''' UPDATE {table} SET {columns} = {placeholder} WHERE id = ?'''
        self.cursor.execute(sql , (*ticker , id) )
        self.conn.commit()
        return True
    
    def read(self, id:int, columns:tuple, table:str = 'portfolio' ):
        sql = f''' SELECT {columns} FROM {table} WHERE id = ? '''
        a = self.cursor.execute(sql, (id, ))
        if a is None:
            print('s')
        return a 
    def read_all(self, symbol):
        sql = f''' SELECT * FROM portfolio WHERE symbol = ?'''
        return self.cursor.execute(sql, (symbol,))


if __name__ == "__main__":
    DB()