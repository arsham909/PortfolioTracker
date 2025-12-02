import duckdb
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


def insert_values(model_instance):
    output = {}
    data = model_instance.model_dump()
    fields = list(data.keys())
    output["placeholders"] = ", ".join(["?"] * len(fields))
    output["columns"] = ', '.join(fields)
    output["values"] = tuple(data.values())
    output["data"] = data
    output["fields"] = fields
    return output


class DuckdbManager:
    ''' class for managing the duck db database '''
    def __init__(self, name: str = DATABASE):
        ''' create the database and the tables '''
        self._db = duckdb.connect(name)
        # self.create_tables()

    def get_all_symbols(self):
        ''' get all the symbols '''
        result = self._db.execute('SELECT symbol FROM symbols ').fetchall()
        return [row[0] for row in result]

    def create_tables(self, tables_name: str = TABLES_NAME):
        ''' create the tables '''
        with open(f'{tables_name}', 'r') as f:
            self._db.execute(f.read())

    def add_symbol(self, table_name: str, model_instance):
        output = insert_values(model_instance)
        query = f'''INSERT INTO {table_name} ({output['columns']}) VALUES
        ({output['placeholders']}) '''
        self._db.execute(query, output["values"])
        return True

    def update_symbol(
        self,
        table_name: str,
        model_instance,
        key_field: str = 'symbol'
    ):
        """ updating the fields """
        data = model_instance.model_dump()
        if key_field not in data:
            raise ValueError(f"{key_field} is not in data")
        key_value = data.pop(key_field)
        clause = ", ".join([f"{field} = ?" for field in data.keys()])
        values = list(data.values())
        values.append(key_value)
        query = f"""UPDATE {table_name} SET {clause} WHERE {key_field} = ?"""
        self._db.execute(query, tuple(values))

    def insert_trade(self, model_instance,):
        """ inserting trade into the table """
        output = insert_values(model_instance)
        query = f""" INSERT INTO portfolio ({output['columns']})
        VALUES ({output['placeholders']})"""
        self._db.execute(query, output['values'])
        return True

    def fetch_company_summery(self):
        """ fetch company overview view """
        query = "SELECT * FROM company_overview"
        result = self._db.execute(query)
        return result.df()

    def fetch_portfolio_summery(self):
        """ fetch portfolio summery """
        query = " SELECT * FROM portfolio_summary "
        result = self._db.execute(query)
        return result.df()

    def fetch_all_from_portfolio(self):
        """ fetchall the items from portfolio """
        query = "SELECT * FROM portfolio"
        result = self._db.execute(query)
        return result.df()


d = DuckdbManager()
# print(d.fetch_portfolio_summery())
# if __name__ == "__main__":
#     DuckdbManager()
