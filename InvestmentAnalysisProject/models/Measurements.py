import numpy as np
import pandas as pd
from math import ceil, floor

class Measurements:
    @staticmethod
    def range(data: pd.Series) -> float | None:
        try:
            return data.max() - data.min()
        except Exception as e:
            print(f"There has been an error getting the range: {e}")
            return None
    
    @staticmethod
    def variance(data: pd.Series, diff: int = 1) -> float | None:
        try:
            #Funcion incorporada en pandas (data.var())
            #Aplicar formula varianza poblacional o muestral dependiendo diff
            #Default 1 -> Muestral | 0 -> Poblacional
            average = data.mean()
            sigma = 0
            n = data.shape[0]
            
            for datum in data: sigma += (datum-average)**2
        
            return sigma/(n-diff)
        except Exception as e:
            print(f"There has been an error getting the variance: {e}")
            return None
    
    @staticmethod
    def std_dev(data: pd.Series, diff: int = 1) -> float | None:
        try:
            #Funcion incorporada en pandas (data.std())
            #diff es usado en la operacion de la varianza Default 1 -> Muestral | 0 -> Poblacional
            #Aplicar la raiz cuadrada a la varianza
            return (Measurements.variance(data, diff))**.5 
        
        except Exception as e:
            print(f"There has been an error getting the standar deviation: {e}")
            return None
        
    @staticmethod
    def range_iqr(data: pd.Series) -> float | None:
        try:
            #Solucion manual
            #data = data.sort_values()
            #size = floor(data.shape[0]/4)
            #res = data[size] - data[size*3]
            
            #Solucion usando pandas
            q1 = data.quantile(.25)
            q3 = data.quantile(.75)
            return q1-q3
        
        except Exception as e:
            print(f"There has been an error getting the interquartile range: {e}")
            return None
    
    @staticmethod
    def series_range(data_series: list[pd.Series]) -> pd.DataFrame | None:
        try:
            names = []
            ranges = []
            
            for serie in data_series:
                #Calcular el rango a cada serie de datos y obtener nombre del ticker
                names.append(serie.name[0])
                ranges.append(Measurements.range(serie))
                
            return pd.DataFrame({"Ticker": names, "Range": ranges})
        
        except Exception as e:
            print(f"There has been an error getting the series range: {e}")
            return None
    
    @staticmethod
    def series_variance(data_series: list[pd.Series], diff: int = 1) -> pd.DataFrame | None:
        try:
            names = []
            variance = []
            
            for serie in data_series:
                #Calcular la varianza a cada serie de datos y obtener nombre del ticker
                names.append(serie.name[0])
                variance.append(serie.var(ddof=diff))
                
            return pd.DataFrame({"Ticker": names, "Variance": variance})
        
        except Exception as e:
            print(f"There has been an error getting the series variance: {e}")
            return None
    
    @staticmethod
    def series_std_dev(data_series: list[pd.Series], diff: int = 1) -> pd.DataFrame | None:
        try:
            names = []
            std_dev = []
            
            for serie in data_series:
                #Calcular la desviacion estandar a cada serie de datos y obtener nombre del ticker
                names.append(serie.name[0])
                std_dev.append(serie.std(ddof=diff))
                
            return pd.DataFrame({"Ticker": names, "Standard Deviation": std_dev})
        
        except Exception as e:
            print(f"There has been an error getting the series std_dev: {e}")
            return None
    
    @staticmethod
    def series_range_iqr(data_series: list[pd.Series], diff: int = 1) -> pd.DataFrame | None:
        try:
            names = []
            iqr = []
            
            for serie in data_series:
                #Calcular la desviacion estandar a cada serie de datos y obtener nombre del ticker
                names.append(serie.name[0])
                iqr.append(Measurements.range_iqr(serie))
                
            return pd.DataFrame({"Ticker": names, "IQR Range": iqr})
        
        except Exception as e:
            print(f"There has been an error getting the series range iqr: {e}")
            return None
    
if __name__ == '__main__':
    serie = pd.Series(np.random.randint(1, 120, size=(30,)))
    
    print(f"Range: {Measurements.range(serie)}")
    
    print(f"{"-"*30}")
    
    print(f"Own Functions:\nSample: {Measurements.variance(serie)}\nPoblational: {Measurements.variance(serie, 0)}")
    print(f"Built-in Functions:\nSample: {serie.var()}\nPoblational: {serie.var(ddof=0)}")
    
    print(f"{"-"*30}")
    
    print(f"Own Functions:\nSample Standard Deviation: {Measurements.std_dev(serie)}\nPoblational Standard Deviation: {Measurements.std_dev(serie, 0)}")
    print(f"Built-in Functions:\nSample Standard Deviation: {serie.std()}\nPoblational Standard Deviation: {serie.std(ddof=0)}")
    
    print(f"{"-"*30}")
    
    print(f"Interquartile range: {Measurements.range_iqr(serie)}")