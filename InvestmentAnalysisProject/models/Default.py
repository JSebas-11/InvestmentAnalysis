from typing import Any
from streamlit.delta_generator import DeltaGenerator
from streamlit import tabs
from pandas import Series

class Default:
    clr_primary = "#FF4B4B"
    clr_txt = "#FAFAFA"
    clr_bg_main = "#0E1117"
    clr_bg_sec = "#262730"
    
    @staticmethod
    def to_float_with_format() -> Series:
        try:
            return None
        except Exception as e:
            print(f"There has been an error updating col, it wasn't modified: {e}")
            return None
    
    @staticmethod
    def icn(name: str) -> str:
        return f":material/{name}:"
    
    @staticmethod
    def style_subheader(content: str) -> str:
        return f"""<h2 style='font-size: 40px; margin: 15px;
            text-shadow: 2px 2px {Default.clr_primary}';
            >{content}</h2>"""
    
    @staticmethod
    def style_title(content: str) -> str:
        return f"""<h2 style='font-size: 28px; color: {Default.clr_primary}';
            ><center>{content}<center></h2>
        """
    
    @staticmethod
    def style_icn(content: str) -> str:
        return f"""
            <div style='width: 100px; height: 100px;
                border: solid 2px white; border-radius: 50%;
                background-color: transparent; 
                display: flex; align-items: center; justify-content: center;'>
                    
                    <h1 style='font-size: 48px; margin: 0;
                    text-shadow: 1px 1px black';
                    >{content}</h1>
                    
            </div>
        """
    
    @staticmethod
    def style_hsection(tab: Any, icon: str, title: str, desc: str) -> None:
        data_cols = tab.columns([2, 30, 1])
        data_cols[0].html(Default.style_icn(icon))
        data_cols[1].html(Default.style_subheader(title))
        tab.caption(desc)
    
    @staticmethod
    def gen_interpret_card(delta: DeltaGenerator, name: str, description: str, formula: str, range: list[str]) -> None:
        expander = delta.expander(f"{name}", expanded=True)
        expander.caption(description)
        expander_cols = expander.columns(2, border=True)
        expander_cols[0].html("<center><h1 style='margin-top: 0; color: red'>Formula:</h1><center>")
        expander_cols[0].latex(formula)
        expander_cols[1].html("<center><h1 style='margin-top: 0; color: red'>Interpretation:</h1><center>")
        expander_cols[1].html(f"""
            <div style='display: flex; flex-direction: column; align-items: center;'>
                <p>< {range[0]} <span style='color: green'>Low</span></p>
                <p>[{range[0]} - {range[1]}] <span style='color: yellow'>Moderate</span></p>
                <p>>{range[1]} <span style='color: red'>High</span></p>
            </div>
        """)
        
    @staticmethod
    def gen_card(ticker: str, std_dev: str | float, variance: str | float,
                range: str | float, range_iqrt: str | float) -> str:
        return f"""
            <div style='width: 325px; height: 500px; border: 3px solid {Default.clr_txt};
            border-radius: 15px 15px 0 0; background-color: {Default.clr_bg_main};
            display: flex; flex-direction: column;'>
            
                <div style='background-color: {Default.clr_bg_main}; height: 30%; border-radius: 12px 12px 0 0;
                border-bottom: 3px solid {Default.clr_txt}; display: flex; flex-direction: column; align-items: center;'>
                    
                    <p style='font-size: 48px; margin: 0;'>🏦</p>
                    <p style='font-size: 36px; font-weight: bold; margin: 0;
                    text-shadow: 2px 2px {Default.clr_primary}; text-decoration: underline;'>{ticker}</p>
                    
                </div>
                
                <div style='background-color: {Default.clr_bg_sec}; height: 70%; border-radius: 0 0 12px 12px;
                display: grid; grid-template-rows: repeat(3, 1fr); grid-template-columns: repeat(4, 1fr)'>
                    
                    <div style='grid-row: 1; grid-column: span 4'>
                        <center><h1>💰 Financial Metrics</h1><center>
                    </div>
                    <div style='grid-row: 2; grid-column: span 2; outline: 2px solid white;
                    display: flex; flex-direction: column; align-items: center; justify-content: center;'>
                        <h4 style='text-decoration: underline; color: {Default.clr_primary}'>📐 Std. Deviation:</h4>
                        <h2 style='margin-top: 0'>{std_dev}</h2>
                    </div>
                    <div style='grid-row: 2; grid-column: 3 / span 2; outline: 2px solid white;
                    display: flex; flex-direction: column; align-items: center; justify-content: center;'>
                        <h4 style='text-decoration: underline; color: {Default.clr_primary}'>📊 Variance:</h4>
                        <h2 style='margin-top: 0'>{variance}</h2>
                    </div>
                    <div style='grid-row: 3; grid-column: span 2; outline: 2px solid white;
                    display: flex; flex-direction: column; align-items: center; justify-content: center;'>
                        <h4 style='text-decoration: underline; color: {Default.clr_primary}'>↕️ Range:</h4>
                        <h2 style='margin-top: 0'>{range}</h2>
                    </div>
                    <div style='grid-row: 3; grid-column: 3 / span 2; outline: 2px solid white;
                    display: flex; flex-direction: column; align-items: center; justify-content: center;'>
                        <h4 style='text-decoration: underline; color: {Default.clr_primary}'>↕️ Range Interqtl:</h4>
                        <h2 style='margin-top: 0'>{range_iqrt}</h2>
                    </div>
                    
                </div>
                
            </div>
        """