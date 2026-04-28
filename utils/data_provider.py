import streamlit as st
import pandas as pd

@st.cache_data
def load_excel_data(file_path='CardInfographic.xlsx'):
    """
    Loads and cleans the executive card data from Excel.
    """
    try:
        # Based on analysis, headers are at row 12 (0-indexed)
        df = pd.read_excel(file_path, header=12)
        
        # Data Cleaning
        df = df.dropna(subset=['BranchName'])
        df.columns = [c.strip() for c in df.columns]
        
        # Convert numeric columns
        numeric_cols = ['TotalCount', 'RankNo', 'Total No of Card', 'Total CASA', 'Daily Average']
        for col in numeric_cols:
            df[col] = pd.to_numeric(df[col], errors='coerce')
            
        # Ensure Region names are clean
        df['RegionName'] = df['RegionName'].str.strip()
        
        return df
    except Exception as e:
        st.error(f"Error in Data Provider: {e}")
        return pd.DataFrame()

def get_filtered_data(df, selected_regions=None, selected_branches=None):
    """
    Applies filters to the dataframe.
    """
    filtered_df = df.copy()
    if selected_regions:
        filtered_df = filtered_df[filtered_df['RegionName'].isin(selected_regions)]
    if selected_branches:
        filtered_df = filtered_df[filtered_df['BranchName'].isin(selected_branches)]
    return filtered_df
