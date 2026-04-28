import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from PIL import Image

# Set page configuration
st.set_page_config(
    page_title="Card Infographic Executive Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for the theme
st.markdown(f"""
    <style>
    :root {{
        --primary-color: #4D8FD8;
    }}
    .main {{
        background-color: #f8f9fa;
    }}
    .stMetric {{
        background-color: #ffffff;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        border-left: 5px solid #4D8FD8;
    }}
    div[data-testid="stSidebar"] {{
        background-color: #ffffff;
    }}
    .stHeader {{
        color: #4D8FD8;
    }}
    h1, h2, h3 {{
        color: #2c3e50;
    }}
    </style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    # Read the data starting from the branch-wise section
    # Based on inspection, headers are at row 12 (0-indexed)
    df = pd.read_excel('CardInfographic.xlsx', header=12)
    
    # Drop empty rows and columns if any
    df = df.dropna(subset=['BranchName'])
    
    # Clean column names
    df.columns = [c.strip() for c in df.columns]
    
    # Convert numeric columns
    numeric_cols = ['TotalCount', 'RankNo', 'Total No of Card', 'Total CASA', 'Daily Average']
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')
        
    return df

def main():
    # Load Data
    try:
        df = load_data()
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return

    # Sidebar
    st.sidebar.image("logo.png", use_container_width=True)
    st.sidebar.title("Dashboard Filters")
    
    # Filters
    regions = sorted(df['RegionName'].unique().tolist())
    selected_region = st.sidebar.multiselect("Select Region", options=regions, default=regions)
    
    # Filter data based on region
    filtered_df = df[df['RegionName'].isin(selected_region)]
    
    branches = sorted(filtered_df['BranchName'].unique().tolist())
    selected_branch = st.sidebar.multiselect("Select Branch", options=branches, default=branches)
    
    # Final filtered data
    display_df = filtered_df[filtered_df['BranchName'].isin(selected_branch)]

    # Main Dashboard Header
    col1, col2 = st.columns([1, 4])
    with col1:
        st.image("logo.png", width=150)
    with col2:
        st.title("Card Infographic Executive Dashboard")
        st.markdown("Professional Analytics for Branch-wise Card Performance")

    st.divider()

    # KPI Metrics
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        total_cards = display_df['Total No of Card'].sum()
        st.metric("Total Cards Issued", f"{total_cards:,.0f}")
    with m2:
        total_casa = display_df['Total CASA'].sum()
        st.metric("Total CASA", f"{total_casa:,.0f}")
    with m3:
        avg_daily = display_df['Daily Average'].mean()
        st.metric("Avg Daily Issuance", f"{avg_daily:.2f}")
    with m4:
        total_branches = len(display_df)
        st.metric("Active Branches", total_branches)

    # Visualizations
    st.subheader("📊 Performance Analytics")
    
    v1, v2 = st.columns(2)
    
    with v1:
        # Region-wise Total Cards
        region_stats = display_df.groupby('RegionName')['Total No of Card'].sum().reset_index()
        fig_region = px.bar(
            region_stats, 
            x='RegionName', 
            y='Total No of Card',
            title='Total Cards by Region',
            color_discrete_sequence=['#4D8FD8']
        )
        fig_region.update_layout(xaxis_tickangle=-45)
        st.plotly_chart(fig_region, use_container_width=True)

    with v2:
        # Top 10 Branches by Total Cards
        top_branches = display_df.nlargest(10, 'Total No of Card')
        fig_top = px.bar(
            top_branches,
            x='BranchName',
            y='Total No of Card',
            title='Top 10 Branches by Total Cards',
            color='Total No of Card',
            color_continuous_scale='Blues'
        )
        st.plotly_chart(fig_top, use_container_width=True)

    v3, v4 = st.columns(2)
    
    with v3:
        # CASA vs Total Cards Relationship
        fig_scatter = px.scatter(
            display_df,
            x='Total CASA',
            y='Total No of Card',
            size='Daily Average',
            color='RegionName',
            hover_name='BranchName',
            title='CASA vs Total Cards (Size = Daily Avg)',
            labels={'Total CASA': 'Total CASA Accounts', 'Total No of Card': 'Number of Cards'}
        )
        st.plotly_chart(fig_scatter, use_container_width=True)

    with v4:
        # Distribution of Daily Average
        fig_hist = px.histogram(
            display_df,
            x='Daily Average',
            nbins=20,
            title='Distribution of Daily Average Issuance',
            color_discrete_sequence=['#4D8FD8'],
            marginal='box'
        )
        st.plotly_chart(fig_hist, use_container_width=True)

    # Statistical Analysis
    st.subheader("📈 Statistical Analysis")
    
    s1, s2 = st.columns([1, 2])
    
    with s1:
        st.write("**Summary Statistics**")
        stats = display_df[['Total No of Card', 'Total CASA', 'Daily Average']].describe().T
        st.dataframe(stats.style.format("{:.2f}"))

    with s2:
        st.write("**Correlation Matrix**")
        corr = display_df[['Total No of Card', 'Total CASA', 'Daily Average', 'TotalCount']].corr()
        fig_corr = px.imshow(
            corr,
            text_auto=True,
            aspect="auto",
            title="Correlation Heatmap",
            color_continuous_scale='RdBu_r'
        )
        st.plotly_chart(fig_corr, use_container_width=True)

    # Data Drill-down
    with st.expander("🔍 Detailed Data View"):
        st.dataframe(display_df, use_container_width=True)

if __name__ == "__main__":
    main()
