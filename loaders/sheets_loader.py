import pandas as pd
from .base import DataLoader

class GoogleSheetLoader(DataLoader):

    def __init__(self, csv_url: str):
        self.csv_url = csv_url

    def load(self) -> pd.DataFrame:
        return pd.read_csv(self.csv_url)
