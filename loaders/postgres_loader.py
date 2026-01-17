import pandas as pd
from sqlalchemy import create_engine
from .base import DataLoader

class PostgresLoader(DataLoader):

    def __init__(self, connection_url: str, table: str):
        self.engine = create_engine(connection_url)
        self.table = table

    def load(self) -> pd.DataFrame:
        query = f"SELECT * FROM {self.table}"
        return pd.read_sql(query, self.engine)
