import streamlit as st
from models.Default import Default as defl
from models.DataSource import DataSource
from models.Sections import Sections
from models.DataYFinance import DataYFinance

@st.cache_data
def load_data() -> bool:
    st.session_state.datasource = DataSource()
    return st.session_state.datasource.load()

@st.cache_data
def load_yf_data() -> DataYFinance:
    st.session_state.yf_data = DataYFinance(['VUAA.L', 'CNDX.L', 'BOTZ.L', 'SMH.L'])
    return st.session_state.yf_data.load_tickers_data()

def main() -> None:
    #--------------------------GLOBAL VARIABLES--------------------------
    st.set_page_config(page_title="Portfolio Analysis", page_icon=defl.icn("finance"), layout="wide")
    data_loaded = load_data()
    data_loaded_yf = load_yf_data()
    datasource: DataSource = st.session_state.datasource
    yf_data: DataYFinance = st.session_state.yf_data
    
    if 'uni_tech' not in st.session_state:
        st.session_state.uni_tech = datasource.unify_tech_etfs()
    
    if 'uni_etfs' not in st.session_state:
        st.session_state.uni_etfs = datasource.unify_tech_sp("outer")
    
    if 'common_stocks' not in st.session_state:
        st.session_state.common_stocks = datasource.unify_tech_sp("inner")
    
    if 'all_stock_other' not in st.session_state:
        st.session_state.all_stock_other = datasource.global_stocks_others()
    
    if 'stocks_comparation' not in st.session_state:
        st.session_state.stocks_comparation = datasource.common_comparation()

    df_tech_etfs = st.session_state.uni_tech
    df_tech_sp_all = st.session_state.uni_etfs
    df_tech_sp_common = st.session_state.common_stocks
    df_all_stock_other = st.session_state.all_stock_other
    df_stocks_comparation = st.session_state.stocks_comparation
    
    #--------------------------HEADER--------------------------
    st.write(f"<h1 style='color:{defl.clr_primary}; text-decoration:underline'><center>ETF's Portfolio Analysis<center></h1>",
        unsafe_allow_html=True)
    st.write("<p><center>Review for my ETFs' holdings and find out their correlation and other information<center></p>",
        unsafe_allow_html=True)
    
    st.divider()
    
    if data_loaded and data_loaded_yf: 
        st.success("Data loaded succesfully", icon=defl.icn("check_circle"))
    else: 
        st.error("There has been an error loading csv data or yfinance data", icon=defl.icn("priority_high"))
    
    st.divider()
    
    tab1, tab2, tab3, tab4, tab5 = st.tabs(
        ["📄 RAW DATA", "🧮 ETFs TABLE", "💹 ASSETS CHART", "🔍 ANALYSIS", "🔗 CORRELATION"]
    )
    
    #--------------------------SECTIONS--------------------------
    Sections.raw_data(tab1, data_loaded, datasource)
    Sections.etfs_table(tab2, [df_tech_etfs, df_tech_sp_all, df_tech_sp_common])
    Sections.assets_chart(tab3, [df_all_stock_other, df_stocks_comparation], datasource)
    
    if data_loaded_yf: Sections.assets_analysis(tab4, yf_data)
    else: tab4.error("YFinance df is not available", icon=defl.icn("priority_high"))
    
    if data_loaded_yf: Sections.assets_correlation(tab5, yf_data)
    else: tab4.error("YFinance df is not available", icon=defl.icn("priority_high"))
       
if __name__ == '__main__':
    main()