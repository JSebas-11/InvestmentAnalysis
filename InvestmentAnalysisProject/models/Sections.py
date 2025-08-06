import streamlit as st
from streamlit.delta_generator import DeltaGenerator
from pandas import DataFrame, merge
from models.Default import Default as defl
from models.DataSource import DataSource
from models.DataVisualization import DataVisualization as dv
from models.DataYFinance import DataYFinance
from models.Measurements import Measurements

class Sections:
    #--------------------------RAW FILE DATA INFORMATION--------------------------
    @staticmethod
    def raw_data(tab: DeltaGenerator, data_loaded: bool, datasource: DataSource):
        defl.style_hsection(tab, "🗂️", "ETFs RAW Assets:", "Raw ETFs' information from files")
        
        if data_loaded:
            #Mostrar en un dataframe la data cruda proveniente de los archivos csv
            tab.divider()
            
            tab.html(defl.style_title("TECH:"))
            col1, col2, col3 = tab.columns(3)
            
            col1.html(defl.style_title("CNDX"))
            col1.dataframe(datasource.cndx)
            col2.html(defl.style_title("BOTZ"))
            col2.dataframe(datasource.botz)
            col3.html(defl.style_title("SMH"))
            col3.dataframe(datasource.smh)
            
            tab.divider()
            
            col4, col5, col6 = tab.columns(3)
            col4.html(defl.style_title("S&P500 - VUAA"))
            col4.dataframe(datasource.vuaa)
            col5.html(defl.style_title("GLOBAL - EIMI"))
            col5.dataframe(datasource.eimi)
            col6.html(defl.style_title("BONDS - AGGG"))
            col6.dataframe(datasource.aggg)
    
    #--------------------------ETFs CONVERGENTION INFORMATION--------------------------
    @staticmethod
    def etfs_table(tab: DeltaGenerator, etf_info: list[DataFrame]):
        defl.style_hsection(tab, "📊", "ETFs Table:", "ETFs Assets comparation")
        tab.divider()
        
        tech_stocks = etf_info[0]
        all_stocks = etf_info[1]
        common_stocks = etf_info[2]
        
        #Mostrar en un dataframe la informacion de los ETFs combinados para comparar el peso de las acciones
        if tech_stocks is not None:
            tab.html(defl.style_title("CNDX - BOTZ - SMH"))
            tab.dataframe(tech_stocks)
        
        tab.divider()
        
        if all_stocks is not None:
            tab.html(defl.style_title("VUAA - CNDX - BOTZ - SMH"))
            tab.html(defl.style_title("ALL"))
            tab.dataframe(all_stocks)
        
        if common_stocks is not None:
            tab.html(defl.style_title("COMMON STOCKS"))
            tab.dataframe(common_stocks)
    
    #--------------------------ASSETS CHARTS--------------------------
    @staticmethod
    def assets_chart(tab: DeltaGenerator, etf_info: list[DataFrame], datasource: DataSource):
        defl.style_hsection(tab, "📈", "ETFs Assets Charts:", "ETFs Assets chart, global ETFs or customized")
        tab.divider()
        
        df_all_stocks = etf_info[0]
        df_stocks_comparation = etf_info[1]
        
        tab.html(defl.style_title("Current ETFs"))
        cols = tab.columns([1, 5, 5, 1])
        if df_all_stocks is not None:
            #Grafico de torta para comparar los pesos totales de las acciones de los 4 ETFs
            cols[1].pyplot(dv.gen_pie(
                df_all_stocks['Weight Percentage'], df_all_stocks['Ticker'], "Total Stocks Weight (%)"
                )
            )
        
        if df_stocks_comparation is not None:
            #Grafico de torta para comparar los pesos de acciones que se encuentran en varios ETFs vs unicas
            cols[2].pyplot(dv.gen_pie(
                df_stocks_comparation['Weight Percentage'], df_stocks_comparation['Clasification'], "Stocks Comparation"
                )
            )
        
        tab.divider()
        
        tab.html(defl.style_title("Customized Chart"))
        tab.html(f"<p style='color: {defl.clr_txt}'><center>Customized data to create your own chart<center></p>")
        
        #Select_box con la informacion a graficar del etf seleccionado desde el csv cargado
        cols = []
        disabled = True
        
        chart_cols = tab.columns([1, 2, 1])
        custom_df_name = chart_cols[1].selectbox("Data Source:", datasource.efts_list, index=None, placeholder="ETF data source")
        if custom_df_name is not None:
            custom_df = datasource.get_etf_by(custom_df_name) 
            cols = list(custom_df.columns)
            disabled = False
        
        kinds = {
            "RELPLOT": ["scatter", "line"],
            "DISPLOT": ["hist", "kde", "ecdf"],
            "CATPLOT": ["strip", "swarm", "box", "violin", "boxen", "point", "bar", "count"]
        }
        chart_cols2 = tab.columns([1, 2, 2, 1])
        chart_type = chart_cols2[1].selectbox("Chart Type:", ["RELPLOT", "DISPLOT", "CATPLOT"])
        chart_kind = chart_cols2[2].selectbox("Chart Kind:", kinds.get(chart_type))
        
        chart_cols3 = tab.columns([1, 2, 2, 1])
        custom_df_axis_x = chart_cols3[1].selectbox("Axis X Data:", cols, disabled=disabled)
        cols.insert(0, "None")
        custom_df_axis_y = chart_cols3[2].selectbox("Axis Y Data:", cols, disabled=disabled)
        
        chart_cols4 = tab.columns([1, 2, 2, 1])
        operation = chart_cols4[1].selectbox("Agreggate function to apply:",
            ["count", "sum", "mean", "median", "min", "max", "std", "var", "first", "last", "nunique"],
            disabled=disabled
        )
        group = chart_cols4[2].radio("Group by axis X?:", [True, False], disabled=disabled)
        
        btn_cols = tab.columns([9, 2, 9])
        if btn_cols[1].button("Generate chart", type="primary", icon=defl.icn("add_chart"), disabled=disabled):
            fig_chart = dv.gen_chart(custom_df, custom_df_axis_x, custom_df_axis_y, chart_type, chart_kind, operation, group)
            if fig_chart is not None:
                fig_cols = tab.columns([1, 10, 1])
                fig_cols[1].pyplot(fig_chart)
            else: 
                tab.warning("Error generating chart, take a look at the console to see the problem", icon=defl.icn("warning"))
    
    #--------------------------ASSETS ANALYSIS--------------------------
    @staticmethod
    def assets_analysis(tab: DeltaGenerator, yf_data: DataYFinance):
        defl.style_hsection(tab, "🧠", "ETFs Assets Analysis:", "ETFs Assets performance, profitability, and volatility")
        tab.divider()
        
        df_monthly = yf_data.df_yfinance_monthly
        df_weekly = yf_data.df_yfinance_weekly
        
        #--------------------------current prices subSection--------------------------
        last_date = str(df_weekly.index.max()).split()[0] #Remover parte de m:s:ms de la fecha
        tab.html(defl.style_title(f"Prices updated ({last_date})"))
        
        last_two_dates = df_weekly.tail(2)
        #.columns devuelve tupla (ticker, close-value), por lo que obtenemos los tickers
        tickers = set([ticker[0] for ticker in df_weekly.columns])
        #Obtener ultimo precio y penultimo de acuerdo a los tickers y almacenarlos en una tupla dentro de la lista
        prices = [(last_two_dates[ticker, 'Close'].iloc[0], last_two_dates[ticker, 'Close'].iloc[1]) for ticker in tickers]
        
        curr_prices = tab.columns([3, 2, 2, 2, 2, 3])
        i = 1
        for ticker, price in zip(tickers, prices):
            penultimate_price = round(price[0], 2)
            last_price = round(price[1], 2)
            #Cambio del precio de ultima semana respecto a la anterior
            price_dif = round(last_price - penultimate_price, 2)
            curr_prices[i].metric(ticker, f"${last_price}", delta=price_dif)
            i += 1
        
        tab.divider()
        
        #--------------------------Price-Volume subSection--------------------------
        tab.html(defl.style_title("ETFs Price-Volume Performance"))
        
        perf_vol = tab.columns([1, 10, 10, 1])
        
        #Extraer columna de precios y volume mensuales de cada ticker
        df_monthly_prices = [df_monthly.loc[:, (ticker, "Close")] for ticker in tickers]
        df_monthly_volume = [df_monthly.loc[:, (ticker, "Volume")] for ticker in tickers]

        price_chart = dv.gen_plot_multi_chart(df_monthly.index, df_monthly_prices,
            "Price Performance", ["Dates (quarter)", "Prices"], 50, 3
        )
        vol_chart = dv.gen_plot_multi_chart(df_monthly.index, df_monthly_volume,
            "Volume Behavior", ["Dates (quarter)", "Volume"], 500000, 3
        )
        
        if price_dif is not None:
            perf_vol[1].pyplot(price_chart)
        if vol_chart is not None:
            perf_vol[2].pyplot(vol_chart)
        
        tab.divider()
        
        #--------------------------CUM. Rentability subSection--------------------------
        tab.html(defl.style_title("ETFs CCUMULATIVE RENTABILITY"))
        
        cols_rentability = tab.columns([3, 3, 2, 3], gap=None)
        cols_rentability[1].html("<h3><center>Formula used for calculating cumulative return:<center></h3>")
        cols_rentability[2].latex(r"(\frac{Current Price}{Initial Price}-1)*100")
        
        rentabilities = [
            #Aplicar la formula para la rentabilidad a cada ticker
            ((df_monthly[ticker, 'Close'].iloc[-1]/df_monthly[ticker, 'Close'].iloc[0]) - 1) * 100
            for ticker in tickers
        ]
        
        data_rent = [(tick, rent) for tick, rent in zip(tickers, rentabilities)]
        df_rent = DataFrame(data=data_rent, columns=['Ticker', 'Rentability'])
        
        rent_chart = dv.gen_custombar_chart(df_rent['Ticker'], df_rent['Rentability'], 
            f"Rentability since: {str(df_weekly.index.min()).split()[0]}", "Rentability (%)", 5
        )
        
        cols2_rentability = tab.columns([2, 4, 2])
        if rent_chart is not None:
            cols2_rentability[1].pyplot(rent_chart)
            
        tab.divider()
        
        #--------------------------Measurements subSection--------------------------
        tab.html(defl.style_title("ETFs Measurements"))
        
        #Expander desplegable con informacion de los datos sobre los ETFs (formulas, interpretacion resultados)
        expander_col = tab.columns([2, 6, 2])
        expander_info = expander_col[1].expander("Measurements Overview", icon=defl.icn("chat_info"))
        
        #Contenido con la informacion de las metricas usadas
        expander_sbcols = expander_info.columns(2)
        defl.gen_interpret_card(expander_sbcols[0], "Range", 
            "Measures the total spread of the dataset by subtracting the minimum value from the maximum. It's a quick way to see how wide the data is distributed.",
            r"R = max(x) - min(x)", ["0.0025", "0.01"])
        defl.gen_interpret_card(expander_sbcols[1], "Interquartile Range", 
            "Measures the middle 50% spread of the data (difference between Q3 and Q1). It is less sensitive to outliers and highlights variability in the central bulk of the data.",
            r"IQR = Q3 - Q1", ["0.0015", "0.005"])
        
        expander_sbcols2 = expander_info.columns(2)
        defl.gen_interpret_card(expander_sbcols2[0], "Variance", 
            "A statistical measure that represents the average squared deviation from the mean. It shows how data points spread out, but in squared units.",
            r"\frac{\sum(x_{i}-\bar{x})^2}{n-1}", ["0.0007", "0.0013"])
        defl.gen_interpret_card(expander_sbcols2[1], "Standard Deviation", 
            "A statistical measure that quantifies how much the values in a dataset deviate from the mean. It reflects the degree of variability or volatility in the data.",
            r"\sqrt{\frac{\sum(x_{i}-\bar{x})^2}{n-1}}", ["0.015", "0.025"])
        
        #Eliminar todas las columnas con segundo nivel 'Volume'
        df_vol = df_weekly.drop(columns=[col for col in df_weekly.columns if col[1] == 'Volume'])

        #Porcentajes de cambio de valores consecutivos
        for ticker in tickers:
            df_vol[(ticker, 'pct_change')] = df_vol[(ticker, 'Close')].pct_change()

        df_vol = df_vol.sort_index(axis=1)
        
        #Calcular los rangos, varianza muestral, desviacion estandar y rango intercuartilico
        # de cada porcentage de cambio de df semanal de cada ticker
        ranges = Measurements.series_range([df_vol[ticker, "pct_change"] for ticker in tickers])
        variances = Measurements.series_variance([df_vol[ticker, "pct_change"] for ticker in tickers])
        std_dev = Measurements.series_std_dev([df_vol[ticker, "pct_change"] for ticker in tickers])
        ranges_iqr = Measurements.series_range_iqr([df_vol[ticker, "pct_change"] for ticker in tickers])
        
        #Unir los df con la data estadistica con su correspondente ticker
        df_stats = merge(merge(ranges, variances, "inner", on="Ticker"), merge(std_dev, ranges_iqr, "inner", on="Ticker"), "inner", on="Ticker")
        df_stats = df_stats.set_index("Ticker")
        
        cols_stat = tab.columns([1, 4, 4, 4, 4, 1])
        if df_stats is not None:
            #De cada ETF extraer la informacion para crear la tarjeta
            for i, ticker in enumerate(df_stats.index, 1):
                data = df_stats.loc[ticker, :]
                card = defl.gen_card(
                    ticker, round(data['Standard Deviation'], 4), round(data['Variance'], 6),
                    round(data['Range'], 4), round(data['IQR Range'], 4)
                )
                cols_stat[i].html(card)
        
        tab.divider()
        
        #--------------------------Boxplot subSection--------------------------
        tab.html(defl.style_title("ETFs Boxplots"))
        
        #Dejar df solo con la columna pct_changue
        df_vol = df_vol.drop(columns=[col for col in df_vol.columns if col[1] == 'Close'])

        #Aplanar multindex a solo el nombre del ETF
        df_vol.columns = [a for a, b in df_vol.columns]
        df_vol = df_vol.dropna()
        #Transformar a long, convertirteindo las columnas a filas y acoplarlas a su data correspondiente
        df_vol = df_vol.reset_index().melt(id_vars="Date", var_name="Ticker", value_name="PCT Change")

        boxplot_cols = tab.columns([1, 4, 1])
        box_chart = dv.gen_boxplot(df_vol, df_vol['Ticker'], df_vol['PCT Change'])
        if box_chart is not None:
            boxplot_cols[1].pyplot(box_chart)
        else: 
            tab.warning("Error generating boxplot, take a look at the console to see the problem", icon=defl.icn("warning"))
    
    
    #--------------------------ASSETS CORRELATION--------------------------
    @staticmethod
    def assets_correlation(tab: DeltaGenerator, yf_data: DataYFinance):
        defl.style_hsection(tab, "⚖️", "ETFs Assets Correlation:", "ETFs correlation by weekly percentual change")
        tab.divider()
        
        #--------------------------Pairplot subSection--------------------------
        tab.html(defl.style_title("ETFs Pearson Correlation Scatter"))
        tab.html("""
            <h3><center>Visual representation of the weekly percentual returns relationship between each ETF. 
            Helps identify positive or negative linear relationships between assets.<center></h3>
        """)
        df_corr = yf_data.df_yfinance_weekly
        
        #Seleccionar los tickers del multinivel y eliminar los repetidos
        tickers = list(set([ticker[0] for ticker in df_corr.columns]))
        
        for ticker in tickers:
            #Hallar el cambio porcentual a las columnas Close de cada Ticker para evaluar las correlaciones
            df_corr[(ticker, 'Percentual Change')] = df_corr[ticker, 'Close'].pct_change()
        
        df_corr = df_corr.dropna().sort_index(axis=1)
        #Dejar unicamente la columna del cambio percentual
        df_corr = df_corr.drop(columns=
            [multi_col for multi_col in df_corr.columns if multi_col[1] != 'Percentual Change']
        )
        
        df_corr.columns = tickers
        
        corr_chart = dv.gen_pairplot(df_corr) 
        corr_cols = tab.columns([1, 4, 1])
        corr_cols[1].pyplot(corr_chart)
        
        tab.divider()
        
        #--------------------------Heatmap subSection--------------------------
        tab.html(defl.style_title("ETFs Pearson Correlation Heatmap"))
        tab.html("""
            <h3><center>Pearson correlation matrix of weekly percentual changes. 
            Values close to 1 or -1 indicate strong positive or negative correlations between assets.<center></h3>
        """)
        
        heatmap = dv.gen_heatmap(df_corr.corr())
        if heatmap is not None:
            corr_cols2 = tab.columns([1, 4, 1])
            corr_cols2[1].pyplot(heatmap)