import streamlit as st
import plotly.express as px
from components.styles import header_component

def render(df):
    header_component("Operational Efficiency", "Analyzing branch-level productivity and growth potential.")

    # Calculate Efficiency Metric
    df['Efficiency'] = (df['Total No of Card'] / df['Total CASA']) * 100
    
    col1, col2 = st.columns(2)

    with col1:
        # Efficiency Distribution
        fig_hist = px.histogram(
            df,
            x='Efficiency',
            nbins=30,
            title='Card-to-CASA Conversion Efficiency (%)',
            color_discrete_sequence=['#2B6CB0'],
            template='plotly_white',
            marginal='box'
        )
        st.plotly_chart(fig_hist, use_container_width=True)

    with col2:
        # Top 10 Most Efficient Branches
        top_eff = df.nlargest(10, 'Efficiency')
        fig_top = px.bar(
            top_eff,
            x='Efficiency',
            y='BranchName',
            orientation='h',
            title='Top 10 Efficient Branches',
            color='Efficiency',
            color_continuous_scale='Greens',
            template='plotly_white'
        )
        fig_top.update_layout(yaxis={'categoryorder':'total ascending'})
        st.plotly_chart(fig_top, use_container_width=True)

    st.subheader("💡 Strategic Insights")
    
    # Identify underperforming high-potential branches
    potential = df[(df['Total CASA'] > df['Total CASA'].median()) & (df['Efficiency'] < df['Efficiency'].median())]
    
    st.write(f"Identified **{len(potential)}** branches with high CASA volume but low card penetration.")
    
    with st.expander("View High-Potential Branches for Growth Campaign"):
        st.dataframe(potential[['BranchName', 'RegionName', 'Total CASA', 'Total No of Card', 'Efficiency']].sort_values('Total CASA', ascending=False))
