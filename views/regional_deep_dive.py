import streamlit as st
import plotly.express as px
from components.styles import header_component

def render(df):
    header_component("Regional Analytics", "In-depth performance analysis by geographical clusters.")

    # Region Selection
    all_regions = sorted(df['RegionName'].unique())
    selected_region = st.selectbox("Focus Region", options=all_regions)
    
    region_df = df[df['RegionName'] == selected_region]

    # Metrics for selected region
    r_cards = region_df['Total No of Card'].sum()
    r_branches = len(region_df)
    r_avg = region_df['Daily Average'].mean()

    c1, c2, c3 = st.columns(3)
    c1.metric("Region Total Cards", f"{r_cards:,.0f}")
    c2.metric("Active Branches", r_branches)
    c3.metric("Region Daily Avg", f"{r_avg:.2f}")

    st.markdown("---")

    # Branch breakdown in region
    fig = px.bar(
        region_df.sort_values('Total No of Card', ascending=False),
        x='BranchName',
        y='Total No of Card',
        title=f'Branch Performance in {selected_region}',
        color='Daily Average',
        color_continuous_scale='Viridis',
        template='plotly_white'
    )
    st.plotly_chart(fig, use_container_width=True)

    # Scatter of CASA vs Cards
    fig_scatter = px.scatter(
        region_df,
        x='Total CASA',
        y='Total No of Card',
        size='Daily Average',
        hover_name='BranchName',
        text='BranchName',
        title='CASA Accounts vs Card Issuance Correlation',
        template='plotly_white',
        trendline="ols"
    )
    fig_scatter.update_traces(textposition='top center')
    st.plotly_chart(fig_scatter, use_container_width=True)
