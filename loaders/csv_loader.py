import pandas as pd
from .base import DataLoader

class CSVLoader(DataLoader):

    def __init__(self, path: str):
        self.path = path

    def load(self) -> pd.DataFrame:
        return pd.read_csv(self.path)
