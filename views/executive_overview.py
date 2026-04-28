import streamlit as st
import plotly.express as px
from components.styles import render_metric_card, header_component

def render(df):
    header_component("Executive Overview", "High-level performance summary across all regions.")

    # Top level metrics
    total_cards = df['Total No of Card'].sum()
    total_casa = df['Total CASA'].sum()
    avg_daily = df['Daily Average'].mean()
    efficiency = (total_cards / total_casa * 100) if total_casa > 0 else 0

    m1, m2, m3, m4 = st.columns(4)
    with m1:
        render_metric_card("Total Cards Issued", f"{total_cards:,.0f}", "+12% vs LY", "up")
    with m2:
        render_metric_card("Total CASA Portfolio", f"{total_casa:,.0f}", "+5.4%", "up")
    with m3:
        render_metric_card("Avg Daily Issuance", f"{avg_daily:.2f}", "-2.1%", "down")
    with m4:
        render_metric_card("Card-to-CASA Ratio", f"{efficiency:.1f}%", "+0.8%", "up")

    st.markdown("---")

    col1, col2 = st.columns([2, 1])

    with col1:
        # Regional Performance Bar Chart
        region_stats = df.groupby('RegionName')['Total No of Card'].sum().sort_values(ascending=False).reset_index()
        fig = px.bar(
            region_stats,
            x='RegionName',
            y='Total No of Card',
            title='Regional Card Issuance Distribution',
            color='Total No of Card',
            color_continuous_scale='Blues',
            template='plotly_white'
        )
        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        # Region Composition Pie
        fig_pie = px.pie(
            region_stats,
            values='Total No of Card',
            names='RegionName',
            title='Market Share by Region',
            hole=0.4,
            template='plotly_white'
        )
        fig_pie.update_traces(textinfo='percent+label')
        st.plotly_chart(fig_pie, use_container_width=True)

    st.subheader("🏆 Top Performing Regions")
    top_regions = region_stats.head(5)
    st.table(top_regions)
