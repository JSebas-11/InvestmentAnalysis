from typing import Any
import matplotlib.pyplot as plt
import seaborn as sns
from pandas import DataFrame, Series
from models.Default import Default as df
from matplotlib.ticker import MultipleLocator
import matplotlib.dates as mdates

class DataVisualization:
    rc_params = rc={
        "figure.facecolor": f"{df.clr_bg_sec}",
        "figure.figsize": (12,10),
        "axes.facecolor": f"{df.clr_bg_main}",
        "axes.edgecolor": f"{df.clr_txt}",

        "axes.titlesize": 18,
        "axes.titleweight": "bold",
        "axes.titlecolor": f"{df.clr_txt}",
        "axes.labelsize": 14,
        "axes.labelcolor": f"{df.clr_txt}",
        "axes.labelweight": "bold",

        "xtick.labelsize": 4,
        "ytick.labelsize": 6,
        "xtick.color": f"{df.clr_txt}",
        "ytick.color": f"{df.clr_txt}",
        
        "grid.color": "#888",
        "grid.linewidth": .5,

        "text.color": f"{df.clr_txt}",
    }
    
    @staticmethod
    def apply_styles():
        sns.set_theme(rc=DataVisualization.rc_params)
    
    @staticmethod
    def gen_pie(data, lbls, tit: str):
        fig, ax = plt.subplots(figsize=(12,10), facecolor=f"{df.clr_bg_sec}")
        
        wedges, txts, autotxs = ax.pie(data, labels=lbls, autopct='%1.2f%%', 
            pctdistance=.9, colors=sns.color_palette("dark")
        )
        
        #Estilizar el grafico
        ax.set_title(tit, fontdict={'color': f"{df.clr_txt}", 'fontweight': 'bold'})
        plt.setp(wedges, edgecolor=f"{df.clr_bg_main}", antialiased=True)
        plt.setp(txts, fontsize=8, color=f"{df.clr_txt}", fontweight='bold')
        plt.setp(autotxs, fontsize=8, color=f"{df.clr_txt}", fontweight='bold')
        
        return fig
    
    @staticmethod
    def gen_chart(data: DataFrame, x: str, y: str, type: str, kind: str, agg_func: str, group: bool):
        try:
            DataVisualization.apply_styles()
            
            chart = None
            if y.upper() == "NONE":
                y = None
            else:
                if group:
                    data = data.groupby(by=x).agg({y: agg_func}).reset_index()
            
            match type.upper():
                case "RELPLOT": 
                    chart = sns.relplot(data, x=x, y=y, kind=kind, palette=sns.color_palette("deep6"))
                case "DISPLOT": 
                    chart = sns.displot(data, x=x, y=y, kind=kind, palette=sns.color_palette("deep6"))
                case "CATPLOT": 
                    chart = sns.catplot(data, x=x, y=y, kind=kind, hue=x, legend=False, palette=sns.color_palette("deep6"))
                case _: ...
            
            for ax in chart.axes.flat:
                ax.tick_params(axis="x", rotation=75)
            
            return chart.figure
        
        except Exception as e:
            print(f"Error generating chart: {e}")
            return None
    
    @staticmethod
    def gen_boxplot(data: DataFrame, x: Any, y: Any):
        try:
            
            fig, ax = plt.subplots(figsize=(10,6), layout="constrained")
            chart = sns.boxplot(data, x=x, y=y, hue=x, linecolor="white", palette=sns.color_palette("deep6"))
            chart.yaxis.set_major_locator(MultipleLocator(0.025))
            chart.tick_params(axis='x', labelsize=12)
            chart.grid()
            
            return fig
        
        except Exception as e:
            print(f"Error generating boxplot chart: {e}")
            return None
    
    @staticmethod
    def gen_plot_multi_chart(x_data: Series, y_data: list[Series], title: str, lbls_names: list[str], y_loc: int, x_month_loc: int):
        try:
            plt.style.use(DataVisualization.rc_params)
            fig, ax = plt.subplots(layout="constrained")
            
            for serie in y_data:
                ax.plot(x_data, serie, label=serie.name[0])
            
            ax.set(title=title, xlabel=lbls_names[0], ylabel=lbls_names[1])
            ax.yaxis.set_major_locator(MultipleLocator(y_loc))
            ax.xaxis.set_major_locator(mdates.MonthLocator(interval=x_month_loc))
            ax.tick_params(axis='x', labelsize=12)
            ax.tick_params(axis='y', labelsize=12)
            ax.grid(True, which="major", axis="both")
            ax.legend()
            fig.autofmt_xdate(rotation=45)
            
            return fig
        
        except Exception as e:
            print(f"Error in gen_plot_multi_chart: {e}")
            return None
    
    @staticmethod
    def gen_custombar_chart(x_data: Series, y_data: Series, title: str, ylabel_name: str, y_loc: int):
        try:
            plt.style.use(DataVisualization.rc_params)
            fig, ax = plt.subplots(layout="constrained")
            
            ax.bar(x_data, y_data, align="edge", color=sns.color_palette("deep6"))
            ax.set(title=title, ylabel=ylabel_name)
            ax.yaxis.set_major_locator(MultipleLocator(y_loc))
            ax.tick_params(axis='y', labelsize=15)
            ax.grid(True, which="major", axis="y")
            ax.axhline(y=0, color='red', linewidth=2)
            
            for i, x_datum, y_datum in zip(range(0, len(x_data)), x_data, y_data):
                ax.text(i, y_datum, s=f"{x_datum}: {round(y_datum, 2)}%",
                    fontdict={"fontsize": 20, "fontweight": "bold"})
            
            return fig
        
        except Exception as e:
            print(f"Error in gen_plot_multi_chart: {e}")
            return None
    
    @staticmethod
    def gen_pairplot(data: DataFrame):
        try:
            plt.style.use(DataVisualization.rc_params)
            chart = sns.pairplot(data, kind="scatter", diag_kind="hist",
                plot_kws={"color": df.clr_primary}, diag_kws={"color": df.clr_primary})
            chart.tick_params(axis='x', labelsize=7)
            chart.tick_params(axis='y', labelsize=7)
            
            return chart.figure
        
        except Exception as e:
            print(f"Error in gen_plot_multi_chart: {e}")
            return None
    
    @staticmethod
    def gen_heatmap(corr_data: DataFrame):
        try:
            plt.style.use(DataVisualization.rc_params)
            
            fig, ax = plt.subplots(figsize=(10, 6), layout="constrained")
            chart = sns.heatmap(corr_data, vmin=-1, vmax=1, annot=True, cmap="coolwarm", square=True)
            chart.tick_params(axis='x', labelsize=15)
            chart.tick_params(axis='y', labelsize=15)
            chart.xaxis.tick_top()
            
            return fig
        
        except Exception as e:
            print(f"Error in gen_plot_multi_chart: {e}")
            return None