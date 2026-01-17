from abc import ABC, abstractmethod
import pandas as pd


# Every data source must obey this.
# No exceptions.
class DataLoader(ABC):

    @abstractmethod
    def load(self) -> pd.DataFrame:
        pass
