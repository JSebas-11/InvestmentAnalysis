import pandas as pd
import numpy as np
import re

class DataSource:
    def __init__(self):
        self.aggg: pd.DataFrame = pd.DataFrame()
        self.botz: pd.DataFrame = pd.DataFrame()
        self.cndx: pd.DataFrame = pd.DataFrame()
        self.eimi: pd.DataFrame = pd.DataFrame()
        self.smh: pd.DataFrame = pd.DataFrame()
        self.vuaa: pd.DataFrame = pd.DataFrame()
        self.efts_list: list[str] = ["AGGG", "BOTZ", "CNDX", "EIMI", "SMH", "VUAA"]
        
    def load(self) -> bool:
        try:
            self.aggg = pd.read_csv("assets\\data\\AGGG_holdings.csv")
            self.botz = pd.read_csv("assets\\data\\BOTZ_holdings.csv")
            self.cndx = pd.read_csv("assets\\data\\CNDX_holdings.csv")
            self.eimi = pd.read_csv("assets\\data\\EIMI_holdings.csv")
            self.smh = pd.read_excel("assets\\data\\SMH_asof.xlsx")
            self.vuaa = pd.read_excel("assets\\data\\VUAA.xlsx")
            
            return True
        except Exception as e:
            print(f"There has been an error loading csv data: {e}")
            return False
        
    def get_etf_by(self, name: str) -> pd.DataFrame | None:
        try:
            match name.upper():
                case "AGGG": return self.aggg
                case "BOTZ": return self.botz
                case "CNDX": return self.cndx
                case "EIMI": return self.eimi
                case "SMH": return self.smh
                case "VUAA": return self.vuaa
                case _: return None
        except Exception as e:
            print(f"There has been an error getting ETF ({name}): {e}")
            return None
    
    def unify_tech_etfs(self) -> pd.DataFrame | None:
        try:
            #Obtener la informacion necesaria de cada ETF
            new_cndx = self.cndx[['Ticker', 'Weight (%)']].rename(columns={'Weight (%)': 'Net Assets (CNDX)'})
            new_botz = self.botz[['Ticker', 'Net Assets']].rename(columns={'Net Assets': 'Net Assets (BOTZ)'})
            new_smh = self.smh[['Ticker', 'Net Assets']].rename(columns={'Net Assets': 'Net Assets (SMH)'})
            
            #Unificar la informacion de los tickers y assets
            new_botz['Ticker'] = [data[0] for data in new_botz['Ticker'].str.split()]
            new_smh['Ticker'] = [data[0] for data in new_smh['Ticker'].str.split()]
            
            #Hacer uniones de dataframes
            merged_df = new_cndx.merge(new_botz, how="outer", on='Ticker').merge(new_smh, how="outer", on="Ticker")
            
            merged_df = merged_df.fillna(0) #Reemplazar nulls por 0
            
            #Crear columna con el total de acciones
            merged_df['Total Assets'] = merged_df['Net Assets (CNDX)'] + merged_df['Net Assets (BOTZ)'] + merged_df['Net Assets (SMH)']
            
            merged_df = merged_df.sort_values('Total Assets', ascending=False).reset_index(drop=True) #Ordenar y resetear index
            
            return merged_df
        except Exception as e:
            print(f"There has been an error unifying tech ETFs: {e}")
            return None
    
    def unify_tech_sp(self, how: str) -> pd.DataFrame | None:
        try:
            techs = self.unify_tech_etfs() #Obtener la convergencia de los ETFs tecnologicos
            if techs is None:
                print("Tech ETFs is empty in unify_tech_sp")
                return None
            
            #Obtener columnas a utilizar y renombrarlas
            new_vuaa = self.vuaa[['Símbolo', '% de valor de mercado']].rename(
                columns={'Símbolo': 'Ticker', '% de valor de mercado': 'Net Assets (VUAA)'}
            )
            
            #Union con el df de los ETFs tecnologicos
            merged_df = new_vuaa.merge(techs, how=how, on='Ticker').fillna(0)
            
            merged_df['Total Assets'] = merged_df['Net Assets (VUAA)'] + merged_df['Net Assets (CNDX)'] + merged_df['Net Assets (BOTZ)'] + merged_df['Net Assets (SMH)']
            
            #Calculo del porcentaje de peso en el portafolio (tech ETFs + S&P500)
            total_assets = merged_df['Total Assets'].sum()
            merged_df['Weight Percentage'] = merged_df['Total Assets'] * 100 / total_assets
            
            return merged_df.sort_values('Weight Percentage', ascending=False).reset_index(drop=True)
        except Exception as e:
            print(f"There has been an error unifying tech ETFs: {e}")
            return None
    
    def global_stocks_others(self) -> pd.DataFrame | None:
        try:
            all_stocks = self.unify_tech_sp("outer") #Obtener la convergencia de todos los ETFs
            if all_stocks is None:
                print("Tech ETFs is empty in global_stocks_others")
                return None
            
            #Borrar columnas de assets por ETF
            all_stocks = all_stocks.drop(columns=[col for col in all_stocks.columns if bool(re.search(r"Assets", col))])
            
            first31 = all_stocks.head(31) #Obtener las 31 principales acciones del ETF
            others = pd.DataFrame({
                "Ticker": [f"OTHERS ({all_stocks.shape[0]-31})"], 
                #Fila con el acumulado del resto de acciones
                "Weight Percentage": [all_stocks['Weight Percentage'].sum() - first31['Weight Percentage'].sum()]}
            )
            
            return pd.concat([first31, others], ignore_index=True)
            
        except Exception as e:
            print(f"There has been an error getting global and other stocks: {e}")
            return None
    
    def common_comparation(self) -> pd.DataFrame | None:
        try:
            #Obtener la convergencia de todos los ETFs
            all_stocks = self.unify_tech_sp("outer")
            common_stocks = self.unify_tech_sp("inner")
            if all_stocks is None or common_stocks is None:
                print("All or common stocks DF is empty in common_comparation")
                return None
            
            #Filtrar acciones con los tickers que no se encuentren en common
            no_common_stocks = all_stocks[~all_stocks['Ticker'].isin(common_stocks['Ticker'])]
            #Filtrar acciones con los tickers que se encuentren en common
            common_stocks = all_stocks[all_stocks['Ticker'].isin(common_stocks['Ticker'])]

            #Suma de pesos de cada tipo de accion
            common_stocks_weight = common_stocks['Weight Percentage'].sum()
            uncommon_stocks_weight = no_common_stocks['Weight Percentage'].sum()
            
            return pd.DataFrame({
                "Clasification": ["Common Stocks", "No Common Stocks"],
                "Weight Percentage": [common_stocks_weight, uncommon_stocks_weight],
            })
            
        except Exception as e:
            print(f"There has been an error getting global and other stocks: {e}")
            return None
            
     