import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.preprocessing import StandardScaler
import streamlit_lottie as st_lottie
import requests
import time


import streamlit as st
import requests

menu = st.radio(
    "OPERATIONS", 
    [
        "System Documentation",   # ← moved to top
        "Command Center",
        "Neural Forecasting",
        "Global Topology",
        "Live Stream"
    ],
    index=0
)




# ======================================
# PAGE: SYSTEM DOCUMENTATION
# ======================================
if menu == "System Documentation":
    st.title("📘 NEXUS AI — System Documentation")
    st.markdown("### Full Theoretical + Technical Breakdown")

    st.markdown("""
    ---
    ## 🎯 What Is This Platform?

    **NEXUS AI Intelligence Suite** is a high-fidelity analytical dashboard designed to simulate
    enterprise-grade decision support systems. It combines:

    • Data engineering  
    • Machine learning forecasting  
    • visual intelligence  
    • executive dashboards  
    • topology mapping  
    • live system simulation  

    The goal is to convert raw multi-dimensional data into **strategic intelligence**.
    """)

    # ----------------------------
    # SECTION — SYSTEM PURPOSE
    # ----------------------------
    with st.expander("🧠 System Purpose & Philosophy"):
        st.markdown("""
        This platform is designed around three core principles:

        **1. Decision Acceleration**
        - Reduce cognitive load for executives
        - Show insights visually instead of raw numbers

        **2. Predictive Intelligence**
        - Forecast trends instead of only reporting history
        - Use ML models to project outcomes

        **3. Spatial Awareness**
        - Represent performance geographically
        - Show how business is distributed globally

        The system mimics real enterprise intelligence terminals.
        """)

    # ----------------------------
    # SECTION — DATA ENGINE
    # ----------------------------
    with st.expander("⚙️ Data Engine Theory"):
        st.markdown("""
        ### Synthetic Data Generator

        The platform uses a controlled synthetic dataset generator that models:

        - Non-linear revenue curves
        - Seasonal patterns
        - Random noise
        - Tier distribution
        - Regional segmentation

        Mathematical components:

        • Linear growth baseline  
        • Sinusoidal seasonality  
        • Gaussian noise injection  

        This creates realistic business-like volatility.
        """)

    # ----------------------------
    # SECTION — ML FORECASTING
    # ----------------------------
    with st.expander("🤖 Machine Learning Forecasting Logic"):
        st.markdown("""
        ### Gradient Boosting Regressor

        The forecasting engine uses:

        - Ensemble learning
        - Sequential tree boosting
        - Error minimization per stage

        Why Gradient Boosting:

        ✅ Handles non-linear patterns  
        ✅ Strong performance on tabular data  
        ✅ Robust against noise  
        ✅ Industry-grade regression method  

        Features used:

        - Day of year
        - Active users
        - Historical revenue

        Output:

        → 30-day revenue projection curve
        """)

    # ----------------------------
    # SECTION — VISUAL LAYER
    # ----------------------------
    with st.expander("📊 Visualization Intelligence Layer"):
        st.markdown("""
        The visual system is designed for executive readability.

        Chart Types Used:

        • Area charts → trend momentum  
        • Choropleth maps → geographic density  
        • Sunburst charts → hierarchical segmentation  
        • Radar charts → efficiency comparison  
        • KPI metrics → instant signal indicators  

        Design Style:

        - Dark theme = cognitive contrast
        - Glassmorphism = layered depth
        - Neon highlights = attention direction
        """)

    # ----------------------------
    # SECTION — GLOBAL TOPOLOGY
    # ----------------------------
    with st.expander("🌍 Global Topology Concept"):
        st.markdown("""
        Global Topology represents business distribution across regions.

        It answers:

        - Where is revenue strongest?
        - Which region is most efficient?
        - Which tier dominates which geography?

        Visual tools:

        • Geographic heatmaps
        • Region → Tier sunburst hierarchy
        • Efficiency radar comparison

        This mirrors real cloud / infra / market dashboards.
        """)

    # ----------------------------
    # SECTION — LIVE STREAM
    # ----------------------------
    with st.expander("🌐 Live Stream Simulation"):
        st.markdown("""
        Live Stream simulates real-time telemetry.

        Metrics simulated:

        - Active connections
        - API latency
        - Error rate
        - Node performance

        Purpose:

        Demonstrates how streaming metrics dashboards operate
        in production monitoring systems.
        """)

    # ----------------------------
    # SECTION — ARCHITECTURE
    # ----------------------------
    with st.expander("🏗 System Architecture Overview"):
        st.markdown("""
        ### Stack

        Frontend:
        - Streamlit UI
        - Custom CSS glass theme

        Analytics:
        - Pandas
        - NumPy

        ML:
        - Scikit-learn
        - Gradient Boosting

        Visualization:
        - Plotly interactive engine

        Performance:
        - Cached data engine
        - Vectorized aggregation
        """)

    # ----------------------------
    # SECTION — HOW TO READ DASHBOARD
    # ----------------------------
    with st.expander("🧭 How To Read This Dashboard"):
        st.markdown("""
        Recommended reading order:

        1️⃣ Command Center → overall status  
        2️⃣ Forecasting → future trajectory  
        3️⃣ Global Topology → distribution  
        4️⃣ Live Stream → operational signals  

        This flow mirrors executive review pipelines.
        """)

    st.success("Documentation Layer Loaded — System Fully Explainable")

# ======================================
# GLOBAL SETTINGS — MUST BE FIRST
# ======================================
st.set_page_config(
    page_title="NEXUS | AI Intelligence Suite",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ======================================
# SIDEBAR MENU
# ======================================
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2103/2103633.png", width=80)
    st.markdown("## **NEXUS AI**\n`v2.4.0-PREMIUM`")
    st.markdown("---")
# ======================================
# HELPERS
# ======================================
def load_lottieurl(url: str):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()


# ======================================
# PREMIUM CSS — GLASSMORPHISM
# ======================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;800&display=swap');

html, body, [class*="css"]  {
    font-family: 'Inter', sans-serif;
    background-color: #050505;
}

.stApp {
    background: radial-gradient(circle at 50% 50%, #111827 0%, #000000 100%);
}

.glass-card {
    background: rgba(255, 255, 255, 0.03);
    border-radius: 15px;
    padding: 25px;
    border: 1px solid rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(10px);
    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.8);
    margin-bottom: 20px;
}

[data-testid="stMetricValue"] {
    font-size: 2.2rem !important;
    font-weight: 800 !important;
    color: #00f2ff !important;
    text-shadow: 0 0 10px rgba(0, 242, 255, 0.5);
}

#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

.status-online {
    color: #00ff88;
    font-weight: bold;
    font-size: 0.8rem;
    text-transform: uppercase;
}
</style>
""", unsafe_allow_html=True)


# ======================================
# PAGE 0: SYSTEM INTELLIGENCE BRIEF
# ======================================
if menu == "System Intelligence Brief":

    st.markdown("# 🛰️ NEXUS Operational Intelligence")
    st.markdown("### The Convergence of Data Science & Premium Engineering")

    st.markdown("""
    <div class="glass-card">
        <h2 style='color: #00f2ff;'>Welcome to the Intelligence Layer</h2>
        <p style='font-size: 1.1rem;'>
            NEXUS is a high-fidelity <b>Decision Support System</b>.
            This platform transforms raw multi-dimensional data into
            strategic visual intelligence.
        </p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(
            "<div class='glass-card'><h4>📈 Predictive Ops</h4><p>Gradient Boosting models forecasting revenue.</p></div>",
            unsafe_allow_html=True
        )

    with c2:
        st.markdown(
            "<div class='glass-card'><h4>🌐 Global Topology</h4><p>Regional performance and distribution.</p></div>",
            unsafe_allow_html=True
        )

    with c3:
        st.markdown(
            "<div class='glass-card'><h4>⚡ Real-time Pulse</h4><p>Live node monitoring and low-latency streams.</p></div>",
            unsafe_allow_html=True
        )

    st.subheader("🛠️ Technical Stack Architecture")

    st.markdown("""
    | Layer | Technology |
    | :--- | :--- |
    | **Engine** | Python 3.10 / Scikit-Learn |
    | **Intelligence** | Gradient Boosting Regressor |
    | **Interface** | Streamlit Premium / CSS3 |
    | **Graphics** | Plotly Engine (WebGL) |
    """)


# ======================================
# FALLBACK PAGE
# ======================================
else:
    st.title("Other Page")
    st.write("Add your other modules here.")


# ======================================
# DATA ENGINE (FAANG GRADE)
# ======================================
@st.cache_data
def get_synthetic_data(days=365):
    np.random.seed(42)
    dates = pd.date_range(end=datetime.today(), periods=days)
    
    # Generate non-linear complex revenue data
    base = np.linspace(1000, 5000, days)
    seasonal = 500 * np.sin(np.linspace(0, 8 * np.pi, days))
    noise = np.random.normal(0, 200, days)
    revenue = base + seasonal + noise
    
    df = pd.DataFrame({
        "Date": dates,
        "Revenue": revenue,
        "Users": (revenue * 0.15 + np.random.normal(0, 20, days)).astype(int),
        "Cost": revenue * 0.6 + np.random.normal(0, 100, days),
        "Region": np.random.choice(["North America", "EMEA", "APAC", "LATAM"], days),
        "Tier": np.random.choice(["Enterprise", "Mid-Market", "Startup"], days)
    })
    df["Profit"] = df["Revenue"] - df["Cost"]
    df["Margin"] = (df["Profit"] / df["Revenue"]) * 100
    return df

# ======================================
# SIDEBAR NAVIGATION
# ======================================
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2103/2103633.png", width=80)
    st.markdown("## **NEXUS AI**\n`v2.4.0-PREMIUM`")
    st.markdown("---")
    menu = st.radio("OPERATIONS", 
        ["Command Center", "Neural Forecasting", "Global Topology", "Live Stream"],
        index=0)
    
    st.markdown("---")
    st.markdown("### SYSTEM STATUS")
    st.markdown('<p class="status-online">● CLUSTER ONLINE</p>', unsafe_allow_html=True)
    st.caption("Latency: 14ms | Accuracy: 99.2%")

# ======================================
# PAGE 1: COMMAND CENTER (DASHBOARD)
# ======================================
if menu == "Command Center":
    df = get_synthetic_data()
    
    st.markdown("# 💎 Executive Command Center")
    st.markdown("### Strategic Real-Time Overview")

    # Key Metrics Row
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.metric("Gross Revenue", f"${df['Revenue'].iloc[-1]:,.2f}", f"{((df['Revenue'].iloc[-1]/df['Revenue'].iloc[-2])-1)*100:.1f}%")
    with m2:
        st.metric("Active Node Users", f"{df['Users'].iloc[-1]:,}", "12% 📈")
    with m3:
        st.metric("Net Margin", f"{df['Margin'].mean():.1f}%", "-0.4%")
    with m4:
        st.metric("LTV/CAC Ratio", "4.2x", "+0.2")

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    # Advanced Revenue Chart with Range Selector
    fig = px.area(df, x="Date", y="Revenue", color_discrete_sequence=['#00f2ff'])
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font_color="white",
        margin=dict(l=0, r=0, t=30, b=0),
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)')
    )
    st.plotly_chart(fig, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

    col_left, col_right = st.columns([2, 1])
    
    with col_left:
        st.markdown("#### Geographic Revenue Contribution")
        fig2 = px.bar(df.groupby("Region")["Revenue"].sum().reset_index(), 
                      x="Region", y="Revenue", color="Region", 
                      color_discrete_sequence=px.colors.sequential.Ice)
        fig2.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font_color="white")
        st.plotly_chart(fig2, use_container_width=True)

    with col_right:
        st.markdown("#### Tier Distribution")
        fig3 = px.pie(df, names='Tier', values='Revenue', hole=0.7,
                      color_discrete_sequence=['#00f2ff', '#0066ff', '#002244'])
        fig3.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font_color="white")
        st.plotly_chart(fig3, use_container_width=True)

# ======================================
# PAGE 2: NEURAL FORECASTING (ML)
# ======================================
elif menu == "Neural Forecasting":
    st.title("🤖 Neural Prediction Engine")
    df = get_synthetic_data()
    
    # Prep ML Data
    df['Day_of_Year'] = df['Date'].dt.dayofyear
    X = df[['Day_of_Year', 'Users']]
    y = df['Revenue']
    
    # Train advanced model
    model = GradientBoostingRegressor(n_estimators=100, learning_rate=0.1)
    model.fit(X, y)
    
    # Forecast future
    future_days = 30
    last_day = df['Day_of_Year'].iloc[-1]
    future_X = pd.DataFrame({
        'Day_of_Year': range(last_day+1, last_day+future_days+1),
        'Users': [df['Users'].mean()] * future_days
    })
    preds = model.predict(future_X)
    
    # Visualization
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df['Date'], y=df['Revenue'], name="Historical", line=dict(color='#444')))
    
    future_dates = [df['Date'].iloc[-1] + timedelta(days=x) for x in range(1, future_days+1)]
    fig.add_trace(go.Scatter(x=future_dates, y=preds, name="AI Forecast", line=dict(color='#00f2ff', width=4, dash='dot')))
    
    fig.update_layout(template="plotly_dark", title="Revenue Trajectory Projection (30 Days)")
    st.plotly_chart(fig, use_container_width=True)
    
    st.info("💡 **AI Insight:** Gradient Boosting model indicates a 4.2% growth trend in the next cycle based on seasonal volatility.")


# ======================================
# PAGE 3: GLOBAL TOPOLOGY (HIGH-FIDELITY)
# ======================================
elif menu == "Global Topology":

    st.title("🌍 Global Topology Intelligence Grid")
    st.markdown("### Spatial + Hierarchical + Efficiency Intelligence")

    df = get_synthetic_data()

    # ---------------------------
    # REGION → COUNTRY MAPPING
    # ---------------------------
    region_country_map = {
        "North America": "USA",
        "EMEA": "DEU",
        "APAC": "IND",
        "LATAM": "BRA"
    }

    df["ISO"] = df["Region"].map(region_country_map)

    # ---------------------------
    # USER FILTERS
    # ---------------------------
    colf1, colf2 = st.columns(2)

    with colf1:
        selected_tiers = st.multiselect(
            "Select Business Tier",
            df["Tier"].unique(),
            default=list(df["Tier"].unique())
        )

    with colf2:
        selected_regions = st.multiselect(
            "Select Regions",
            df["Region"].unique(),
            default=list(df["Region"].unique())
        )

    filtered = df[
        (df["Tier"].isin(selected_tiers)) &
        (df["Region"].isin(selected_regions))
    ]

    # ---------------------------
    # AGGREGATIONS
    # ---------------------------
    topo = filtered.groupby(["Region","ISO"]).agg({
        "Revenue": "sum",
        "Profit": "sum",
        "Users": "sum"
    }).reset_index()

    # ===========================
    # CHOROPLETH HEATMAP
    # ===========================
    st.markdown("## 🌐 Global Revenue Heat Signature")

    fig_map = px.choropleth(
        topo,
        locations="ISO",
        color="Revenue",
        hover_name="Region",
        projection="natural earth",
        title="Revenue Density by Region",
        template="plotly_dark"
    )

    fig_map.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)'
    )

    st.plotly_chart(fig_map, use_container_width=True)

    # ===========================
    # SUNBURST HIERARCHY
    # ===========================
    st.markdown("## 🧠 Hierarchical Revenue Topology")

    sun = filtered.groupby(["Region","Tier"]).agg({
        "Revenue": "sum"
    }).reset_index()

    fig_sun = px.sunburst(
        sun,
        path=["Region","Tier"],
        values="Revenue",
        template="plotly_dark"
    )

    fig_sun.update_layout(
        paper_bgcolor='rgba(0,0,0,0)'
    )

    st.plotly_chart(fig_sun, use_container_width=True)

    # ===========================
    # RADAR EFFICIENCY CHART
    # ===========================
    st.markdown("## 📡 Regional Efficiency Radar")

    radar = filtered.groupby("Region").agg({
        "Revenue": "mean",
        "Profit": "mean",
        "Users": "mean",
        "Margin": "mean"
    }).reset_index()

    categories = ["Revenue","Profit","Users","Margin"]

    fig_radar = go.Figure()

    for _, row in radar.iterrows():
        fig_radar.add_trace(go.Scatterpolar(
            r=[row[c] for c in categories],
            theta=categories,
            fill='toself',
            name=row["Region"]
        ))

    fig_radar.update_layout(
        polar=dict(radialaxis=dict(visible=True)),
        template="plotly_dark",
        showlegend=True
    )

    st.plotly_chart(fig_radar, use_container_width=True)

    # ===========================
    # EXECUTIVE KPI GRID
    # ===========================
    st.markdown("## 💎 Regional KPI Matrix")

    k1, k2, k3, k4 = st.columns(4)

    k1.metric("Top Region Revenue",
              topo.sort_values("Revenue",ascending=False)["Region"].iloc[0])

    k2.metric("Highest Profit Region",
              topo.sort_values("Profit",ascending=False)["Region"].iloc[0])

    k3.metric("Max User Region",
              topo.sort_values("Users",ascending=False)["Region"].iloc[0])

    k4.metric("Regions Active", len(topo))

    st.success("Topology Intelligence Layer Fully Rendered")


# ======================================
# PAGE 4: LIVE STREAM (SIMULATION)
# ======================================
elif menu == "Live Stream":
    st.title("🌐 Live Node Activity")
    
    placeholder = st.empty()
    
    # Simulation for Live Data
    for i in range(20):
        with placeholder.container():
            c1, c2, c3 = st.columns(3)
            c1.metric("Active Connections", f"{np.random.randint(1000, 1200)}", "+5")
            c2.metric("API Latency", f"{np.random.randint(10, 25)}ms", "-2ms")
            c3.metric("Error Rate", f"{np.random.uniform(0.01, 0.05):.2f}%", "Optimal")
            
            # Dynamic chart
            live_data = pd.DataFrame(np.random.randn(20, 3), columns=['Node A', 'Node B', 'Node C'])
            st.line_chart(live_data)
            
            time.sleep(1)

# ======================================
# FOOTER
# ======================================
st.markdown("---")
st.caption("© 2026 NEXUS Intelligence Systems. Proprietary & Confidential. Data Scientist Terminal.")