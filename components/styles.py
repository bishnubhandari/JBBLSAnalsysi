import streamlit as st

def apply_custom_css():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');

        html, body, [data-testid="stAppViewContainer"] {
            font-family: 'Inter', sans-serif;
            background-color: #F8FAFC;
        }

        /* Sidebar Styling */
        [data-testid="stSidebar"] {
            background-image: linear-gradient(180deg, #1A365D 0%, #2D3748 100%);
            color: white;
            border-right: 1px solid rgba(255,255,255,0.1);
        }
        
        [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] label {
            color: #E2E8F0 !important;
        }

        /* Metric Card Styling */
        .executive-card {
            background: white;
            padding: 1.5rem;
            border-radius: 16px;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.05);
            border: 1px solid #EDF2F7;
            transition: transform 0.2s ease;
        }
        .executive-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.08);
        }
        .card-label {
            color: #718096;
            font-size: 0.875rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.025em;
        }
        .card-value {
            color: #1A202C;
            font-size: 1.875rem;
            font-weight: 700;
            margin-top: 0.25rem;
        }
        .card-delta {
            font-size: 0.875rem;
            font-weight: 600;
            margin-top: 0.5rem;
        }
        .delta-up { color: #38A169; }
        .delta-down { color: #E53E3E; }

        /* Header Styling */
        .main-header {
            font-size: 2.25rem;
            font-weight: 800;
            color: #1A365D;
            margin-bottom: 0.5rem;
        }
        .sub-header {
            color: #4A5568;
            font-size: 1.125rem;
            margin-bottom: 2rem;
        }

        /* Glassmorphism Navigation */
        .nav-item {
            padding: 10px 15px;
            border-radius: 8px;
            margin-bottom: 5px;
            cursor: pointer;
            transition: all 0.3s;
        }
        .nav-item:hover {
            background: rgba(255,255,255,0.1);
        }
        .nav-active {
            background: rgba(255,255,255,0.2);
            font-weight: bold;
        }
        
        /* Plotly adjustments */
        .js-plotly-plot {
            border-radius: 12px;
            overflow: hidden;
            border: 1px solid #EDF2F7;
        }
        </style>
    """, unsafe_allow_html=True)

def render_metric_card(label, value, delta=None, delta_type="up"):
    delta_html = ""
    if delta:
        cls = "delta-up" if delta_type == "up" else "delta-down"
        arrow = "↑" if delta_type == "up" else "↓"
        delta_html = f'<div class="card-delta {cls}">{arrow} {delta}</div>'
        
    st.markdown(f"""
        <div class="executive-card">
            <div class="card-label">{label}</div>
            <div class="card-value">{value}</div>
            {delta_html}
        </div>
    """, unsafe_allow_html=True)

def header_component(title, subtitle):
    st.markdown(f'<div class="main-header">{title}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="sub-header">{subtitle}</div>', unsafe_allow_html=True)
