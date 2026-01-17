from .postgres_loader import PostgresLoader
from .sheets_loader import GoogleSheetLoader
from .csv_loader import CSVLoader

def load_with_fallback(sources):
    last_error = None

    for source in sources:
        try:
            df = source.load()
            if not df.empty:
                return df
        except Exception as e:
            last_error = e

    raise RuntimeError(f"All data sources failed. Last error: {last_error}")
