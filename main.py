import streamlit as st
from utils.data_provider import load_excel_data
from components.styles import apply_custom_css
from views import executive_overview, regional_deep_dive, operational_efficiency

# Page Config
st.set_page_config(
    page_title="Executive Card Intelligence Portal",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

def main():
    # Apply global styles
    apply_custom_css()

    # Load data
    df = load_excel_data()

    if df.empty:
        st.error("Unable to load data. Please check the source file.")
        return

    # Sidebar Navigation
    st.sidebar.image("logo.png", width=200)
    st.sidebar.markdown("---")
    
    st.sidebar.title("Navigation")
    menu_options = {
        "Executive Overview": "overview",
        "Regional Analysis": "regional",
        "Operational Efficiency": "efficiency"
    }
    
    # Use session state to track current page
    if 'current_page' not in st.session_state:
        st.session_state.current_page = "Executive Overview"

    # Custom Sidebar Menu Styling
    for label, key in menu_options.items():
        if st.sidebar.button(label, key=f"btn_{key}", use_container_width=True, 
                             type="primary" if st.session_state.current_page == label else "secondary"):
            st.session_state.current_page = label

    st.sidebar.markdown("---")
    st.sidebar.subheader("Global Filters")
    
    # Persistent Filters
    regions = sorted(df['RegionName'].unique().tolist())
    selected_regions = st.sidebar.multiselect("Filter by Regions", options=regions, default=regions)
    
    filtered_df = df[df['RegionName'].isin(selected_regions)]

    # Branding/Footer in Sidebar
    st.sidebar.v_spacer = st.sidebar.empty() # Simple spacer
    st.sidebar.markdown("---")
    st.sidebar.caption("© 2026 Enterprise Analytics | v2.0-Executive")

    # Routing
    if st.session_state.current_page == "Executive Overview":
        executive_overview.render(filtered_df)
    elif st.session_state.current_page == "Regional Analysis":
        regional_deep_dive.render(filtered_df)
    elif st.session_state.current_page == "Operational Efficiency":
        operational_efficiency.render(filtered_df)

if __name__ == "__main__":
    main()
