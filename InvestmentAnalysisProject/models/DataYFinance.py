import yfinance as yf
from pandas import DataFrame

class DataYFinance:
    def __init__(self, tickers: list[str]):
        self.__tickers = tickers
        self.df_yfinance_weekly: DataFrame | None = None
        self.df_yfinance_monthly: DataFrame | None = None
        
    def load_tickers_data(self) -> bool:
        try:
            #Fecha conveniente desde la cual hay datos completos de los ETFs
            data_weekly = yf.download(self.__tickers, start="2021-11-15",timeout=30,
                interval="1wk", group_by="ticker", auto_adjust=True)
            data_monthly = yf.download(self.__tickers, start="2021-12-01",timeout=30,
                interval="1mo", group_by="ticker", auto_adjust=True)
            #Dejar solo las columnas Close-Volume y conservar el multinivel
            self.df_yfinance_weekly = data_weekly.loc[:, data_weekly.columns.get_level_values(1).isin(['Close', 'Volume'])]
            self.df_yfinance_monthly = data_monthly.loc[:, data_monthly.columns.get_level_values(1).isin(['Close', 'Volume'])]
            
            return True
        except Exception as e:
            print(f"There has been an error in load_tickers_data: {e}")
            return False