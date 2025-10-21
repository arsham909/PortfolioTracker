import duckdb
import pandas as pd
from typing import Type, List
from pydantic import BaseModel
from contextlib import contextmanager


DATABASE = 'test4.duckdb'
TABLES_NAME = 'schema.sql'


@contextmanager
def get_con():
    db = duckdb.connect(DATABASE)
    try:
        yield db
    finally:
        db.close()









class DuckdbManager:
    ''' class for managing the duck db database '''
    def __init__(self, name: str = DATABASE):
        ''' create the database and the tables '''
        self._db = duckdb.connect(name)
        self.create_tables()

    def create_tables(self, tables_name: str = TABLES_NAME):
        ''' create the tables '''
        with open(f'{tables_name}', 'r') as f:
            self._db.execute(f.read())


if __name__ == "__main__":
    
    DuckdbManager()