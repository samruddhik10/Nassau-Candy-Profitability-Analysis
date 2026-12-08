
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Nassau Candy | Profitability Intelligence",
    page_icon="🍬",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data" / "cleaned_nassau_candy.csv"

# ==========================================
# CUSTOM DESIGN / CSS
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #F5F7FB;
}

/* Main content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101C35 0%, #182A4A 100%);
}
/* Date range picker */
section[data-testid="stSidebar"] [data-testid="stDateInput"] input {
    background-color: #FFFFFF !important;
    color: #172033 !important;
    -webkit-text-fill-color: #172033 !important;
    border: 1px solid #CBD5E1 !important;
    opacity: 1 !important;
}
section[data-testid="stSidebar"] [data-testid="stDateInput"] [data-baseweb="input"],
section[data-testid="stSidebar"] [data-testid="stDateInput"] [data-baseweb="input"] > div {
    background-color: #FFFFFF !important;
}
/* Division dropdown */
section[data-testid="stSidebar"] [data-testid="stMultiSelect"] > div > div {
    background-color: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
}

section[data-testid="stSidebar"] [data-testid="stMultiSelect"] input {
    color: #172033 !important;
    -webkit-text-fill-color: #172033 !important;
}

section[data-testid="stSidebar"] [data-testid="stMultiSelect"] svg {
    fill: #172033 !important;
    color: #172033 !important;
}

/* Product search box */
section[data-testid="stSidebar"] [data-testid="stTextInput"] input {
    background-color: #FFFFFF !important;
    color: #172033 !important;
    -webkit-text-fill-color: #172033 !important;
    border: 1px solid #CBD5E1 !important;
    opacity: 1 !important;
}

/* Placeholder text */
section[data-testid="stSidebar"] input::placeholder {
    color: #64748B !important;
    -webkit-text-fill-color: #64748B !important;
    opacity: 1 !important;
}

/* Date input boxes */
section[data-testid="stSidebar"] [data-testid="stDateInput"] input {
    background-color: #FFFFFF !important;
    color: #1F2937 !important;
    -webkit-text-fill-color: #1F2937 !important;
    border: 1px solid #94A3B8 !important;
    border-radius: 8px !important;
    opacity: 1 !important;
}

/* Date input field containers */
section[data-testid="stSidebar"] [data-testid="stDateInput"] [data-baseweb="input"],
section[data-testid="stSidebar"] [data-testid="stDateInput"] [data-baseweb="input"] > div {
    background-color: #FFFFFF !important;
}

/* Date range label */
section[data-testid="stSidebar"] [data-testid="stDateInput"] label {
    color: #FFFFFF !important;
}

/* Calendar icon */
section[data-testid="stSidebar"] [data-testid="stDateInput"] button,
section[data-testid="stSidebar"] [data-testid="stDateInput"] button svg {
    color: #1F2937 !important;
    fill: #1F2937 !important;
}

section[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

section[data-testid="stSidebar"] .stMultiSelect span {
    color: #1F2937 !important;
}

/* Main headings */
h1, h2, h3 {
    color: #172B4D !important;
    font-weight: 700 !important;
}

p {
    color: #526179;
}

/* Hero */
.hero {
    background: linear-gradient(110deg, #142B50, #235C75);
    padding: 30px 34px;
    border-radius: 18px;
    margin-bottom: 25px;
    color: white;
    box-shadow: 0 8px 24px rgba(24, 42, 74, 0.12);
}

.hero h1 {
    color: white !important;
    font-size: 30px;
    margin-bottom: 8px;
}

.hero p {
    color: #D6E6F2;
    font-size: 14px;
    margin-bottom: 0;
}

/* KPI Cards */
.kpi-card {
    background: #FFFFFF;
    border: 1px solid #E7ECF3;
    border-radius: 15px;
    padding: 20px;
    min-height: 125px;
    box-shadow: 0 4px 15px rgba(30, 50, 80, 0.05);
}

.kpi-label {
    color: #718096;
    font-size: 13px;
    font-weight: 600;
    margin-bottom: 12px;
}

.kpi-value {
    color: #172B4D;
    font-size: 26px;
    font-weight: 800;
}

.kpi-icon {
    font-size: 22px;
    margin-bottom: 8px;
}

/* Section headers */
.section-heading {
    color: #172B4D;
    font-size: 21px;
    font-weight: 750;
    margin-top: 25px;
    margin-bottom: 5px;
}

.section-subtitle {
    color: #8491A5;
    font-size: 13px;
    margin-bottom: 18px;
}

/* Chart containers */
div[data-testid="stPlotlyChart"] {
    background: #FFFFFF;
    border: 1px solid #E7ECF3;
    border-radius: 14px;
    padding: 10px;
}

/* Tables */
div[data-testid="stDataFrame"] {
    border: 1px solid #E7ECF3;
    border-radius: 12px;
}

/* Tabs */
button[data-baseweb="tab"] {
    font-weight: 600;
    font-size: 14px;
}

/* Buttons */
.stButton button {
    border-radius: 9px;
    font-weight: 600;
}

footer {
    visibility: hidden;
}
/* Calendar popup – improve date visibility */
[data-baseweb="calendar"] {
    background-color: #FFFFFF !important;
    color: #172033 !important;
}

[data-baseweb="calendar"] * {
    color: #172033 !important;
}

/* Calendar day numbers */
[data-baseweb="calendar"] button {
    background-color: #FFFFFF !important; 
    color: #172033 !important;    
    opacity: 1 !important;
}

/* Calendar weekday names and month/year */
[data-baseweb="calendar"] [role="gridcell"],
[data-baseweb="calendar"] [role="columnheader"] {
    color: #172033 !important;
    opacity: 1 !important;
}

/* Hovered calendar date */
[data-baseweb="calendar"] button:hover {
    background-color: #DBEAFE !important;
    color: #172033 !important;
}

/* Selected calendar date */
[data-baseweb="calendar"] button[aria-selected="true"] {
    background-color: #1D4ED8 !important;
    color: #FFFFFF !important;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# LOAD DATA
# ==========================================

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_PATH)
    data["Order Date"] = pd.to_datetime(
        data["Order Date"], format="mixed"
    )
    return data

df = load_data()

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.markdown("""
<div style="padding:10px 0 25px 0;">
    <h2 style="color:white !important;">🍬 Nassau Candy</h2>
    <p style="color:#AFC4DA !important; font-size:12px;">
        PROFITABILITY INTELLIGENCE
    </p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("### Dashboard Filters")

min_date = df["Order Date"].min().date()
max_date = df["Order Date"].max().date()

date_range = st.sidebar.date_input(
    "📅 Order Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

divisions = sorted(df["Division"].dropna().unique())

selected_divisions = st.sidebar.multiselect(
    "🏢 Business Division",
    divisions,
    default=divisions
)

product_search = st.sidebar.text_input(
    "🔍 Search Product",
    placeholder="Type product name..."
)

margin_threshold = st.sidebar.slider(
    "Minimum Gross Margin (%)",
    min_value=0,
    max_value=100,
    value=0
)

st.sidebar.divider()

st.sidebar.markdown("""
<div style="color:#AFC4DA; font-size:12px; line-height:1.8;">
<b>PROJECT</b><br>
Product Profitability Analysis<br><br>
<b>DATASET</b><br>
Nassau Candy Distributor<br><br>
<b>ANALYSIS PERIOD</b><br>
January 2024 – December 2025
</div>
""", unsafe_allow_html=True)

# ==========================================
# APPLY FILTERS
# ==========================================

filtered = df.copy()

if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date, end_date = date_range

    filtered = filtered[
        (filtered["Order Date"].dt.date >= start_date)
        & (filtered["Order Date"].dt.date <= end_date)
    ]

if selected_divisions:
    filtered = filtered[
        filtered["Division"].isin(selected_divisions)
    ]
else:
    filtered = filtered.iloc[0:0]

if product_search:
    filtered = filtered[
        filtered["Product Name"].str.contains(
            product_search, case=False, na=False
        )
    ]

# ==========================================
# HERO HEADER
# ==========================================

st.markdown("""
<div class="hero">
    <h1>🍬 Profitability Intelligence Dashboard</h1>
    <p>
        Analyze product performance, discover profit opportunities,
        monitor margins and support smarter business decisions.
    </p>
</div>
""", unsafe_allow_html=True)

if filtered.empty:
    st.warning("No data matches the selected filters. Please adjust your filters.")
    st.stop()

# ==========================================
# KPI CALCULATIONS
# ==========================================

sales = filtered["Sales"].sum()
cost = filtered["Cost"].sum()
profit = filtered["Gross Profit"].sum()
units = filtered["Units"].sum()

margin = profit / sales * 100 if sales else 0
profit_per_unit = profit / units if units else 0

def kpi_card(icon, label, value):
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-icon">{icon}</div>
        <div class="kpi-label">{label}</div>
        <div class="kpi-value">{value}</div>
    </div>
    """, unsafe_allow_html=True)

# ==========================================
# OVERVIEW
# ==========================================

st.markdown('<div class="section-heading">📊 Business Overview</div>',
            unsafe_allow_html=True)

st.markdown(
    '<div class="section-subtitle">Key financial indicators for the selected data</div>',
    unsafe_allow_html=True
)

c1, c2, c3, c4 = st.columns(4)

with c1:
    kpi_card("💰", "TOTAL REVENUE", f"${sales:,.2f}")

with c2:
    kpi_card("📈", "GROSS PROFIT", f"${profit:,.2f}")

with c3:
    kpi_card("🎯", "GROSS MARGIN", f"{margin:.2f}%")

with c4:
    kpi_card("📦", "UNITS SOLD", f"{units:,.0f}")

st.write("")

c5, c6 = st.columns(2)

with c5:
    kpi_card("🏭", "TOTAL COST", f"${cost:,.2f}")

with c6:
    kpi_card("💵", "PROFIT PER UNIT", f"${profit_per_unit:,.2f}")

# ==========================================
# PRODUCT AND DIVISION DATA
# ==========================================

product_data = (
    filtered.groupby("Product Name")
    .agg(
        Sales=("Sales", "sum"),
        Cost=("Cost", "sum"),
        Gross_Profit=("Gross Profit", "sum"),
        Units=("Units", "sum")
    )
    .reset_index()
)

product_data["Gross_Margin"] = (
    product_data["Gross_Profit"] / product_data["Sales"] * 100
)

product_data["Profit_Per_Unit"] = (
    product_data["Gross_Profit"] / product_data["Units"]
)

product_data["Profit_Contribution"] = (
    product_data["Gross_Profit"] / profit * 100 if profit else 0
)

visible_products = product_data[
    product_data["Gross_Margin"] >= margin_threshold
].copy()

division_data = (
    filtered.groupby("Division")
    .agg(
        Sales=("Sales", "sum"),
        Cost=("Cost", "sum"),
        Gross_Profit=("Gross Profit", "sum"),
        Units=("Units", "sum")
    )
    .reset_index()
)

division_data["Gross_Margin"] = (
    division_data["Gross_Profit"] / division_data["Sales"] * 100
)

# ==========================================
# CHART THEME
# ==========================================

def style_chart(fig, height=390):
    fig.update_layout(
        height=height,
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(
            family="Inter",
            color="#526179",
            size=12
        ),
        title=dict(
            font=dict(size=16, color="#172B4D")
        ),
        margin=dict(l=25, r=25, t=65, b=45),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )

    fig.update_xaxes(
        showgrid=False,
        linecolor="#E7ECF3"
    )

    fig.update_yaxes(
        gridcolor="#EDF1F6",
        zeroline=False
    )

    return fig

# ==========================================
# DASHBOARD TABS
# ==========================================

tab1, tab2, tab3, tab4 = st.tabs([
    "🏠 Overview",
    "🍫 Product Analysis",
    "🏢 Division Performance",
    "🔎 Margin Diagnostics"
])

# ==========================================
# TAB 1: OVERVIEW
# ==========================================

with tab1:

    st.markdown("### Revenue & Profit Trends")

    monthly = filtered.copy()

    monthly["Month"] = (
        monthly["Order Date"].dt.to_period("M").astype(str)
    )

    monthly_data = (
        monthly.groupby("Month")
        .agg(
            Sales=("Sales", "sum"),
            Gross_Profit=("Gross Profit", "sum")
        )
        .reset_index()
        .sort_values("Month")
    )

    left, right = st.columns(2)

    with left:
        fig = px.area(
            monthly_data,
            x="Month",
            y="Sales",
            title="Monthly Revenue",
            markers=True
        )

        fig.update_traces(
            line_color="#2878B5",
            fillcolor="rgba(40,120,181,0.12)"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    with right:
        fig = px.line(
            monthly_data,
            x="Month",
            y="Gross_Profit",
            title="Monthly Gross Profit",
            markers=True
        )

        fig.update_traces(
            line_color="#16A085",
            line_width=3
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    st.markdown("### Top Performing Products")

    top = product_data.nlargest(5, "Gross_Profit")

    fig = px.bar(
        top.sort_values("Gross_Profit"),
        x="Gross_Profit",
        y="Product Name",
        orientation="h",
        text_auto=".2s",
        title="Top 5 Products by Gross Profit"
    )

    fig.update_traces(marker_color="#2878B5")

    st.plotly_chart(
        style_chart(fig, 350),
        use_container_width=True
    )

# ==========================================
# TAB 2: PRODUCT ANALYSIS
# ==========================================

with tab2:

    st.markdown("### Product Profitability Analysis")

    left, right = st.columns(2)

    with left:
        fig = px.bar(
            visible_products.sort_values("Gross_Profit"),
            x="Gross_Profit",
            y="Product Name",
            orientation="h",
            title="Gross Profit by Product",
            text_auto=".2s"
        )

        fig.update_traces(marker_color="#2878B5")

        st.plotly_chart(
            style_chart(fig, 450),
            use_container_width=True
        )

    with right:
        fig = px.bar(
            visible_products.sort_values("Gross_Margin"),
            x="Gross_Margin",
            y="Product Name",
            orientation="h",
            title="Gross Margin by Product",
            text_auto=".1f"
        )

        fig.update_traces(marker_color="#16A085")

        st.plotly_chart(
            style_chart(fig, 450),
            use_container_width=True
        )

    st.markdown("### Detailed Product Performance")

    st.dataframe(
        visible_products.sort_values(
            "Gross_Profit", ascending=False
        ).round(2),
        use_container_width=True,
        hide_index=True
    )

# ==========================================
# TAB 3: DIVISION PERFORMANCE
# ==========================================

with tab3:

    st.markdown("### Division-wise Financial Performance")

    left, right = st.columns(2)

    with left:
        fig = px.bar(
            division_data,
            x="Division",
            y=["Sales", "Gross_Profit"],
            barmode="group",
            title="Revenue vs Gross Profit"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    with right:
        fig = px.pie(
            division_data,
            names="Division",
            values="Gross_Profit",
            hole=0.55,
            title="Gross Profit Contribution",
            color_discrete_sequence=[
                "#2878B5", "#16A085", "#8E65C5"
            ]
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent+label"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    st.markdown("### Division Summary")

    st.dataframe(
        division_data.round(2),
        use_container_width=True,
        hide_index=True
    )

# ==========================================
# TAB 4: MARGIN DIAGNOSTICS
# ==========================================

with tab4:

    st.markdown("### Cost vs Margin Diagnostics")

    fig = px.scatter(
        visible_products,
        x="Sales",
        y="Gross_Margin",
        size="Gross_Profit",
        color="Division" if "Division" in visible_products.columns else None,
        hover_name="Product Name",
        title="Revenue vs Gross Margin",
        labels={
            "Sales": "Revenue ($)",
            "Gross_Margin": "Gross Margin (%)"
        }
    )

    st.plotly_chart(
        style_chart(fig, 450),
        use_container_width=True
    )

    st.markdown("### Margin Risk Assessment")

    low_margin = product_data[
        product_data["Gross_Margin"] < 30
    ].sort_values("Gross_Margin")

    if low_margin.empty:
        st.success("No products have gross margins below 30%.")
    else:
        st.warning(
            f"{len(low_margin)} product(s) have gross margins below 30%."
        )

        st.dataframe(
            low_margin.round(2),
            use_container_width=True,
            hide_index=True
        )

    st.markdown("### Profit Concentration Analysis")

    pareto = product_data.sort_values(
        "Gross_Profit", ascending=False
    ).copy()

    pareto["Cumulative Profit (%)"] = (
        pareto["Gross_Profit"].cumsum() / profit * 100
        if profit else 0
    )

    fig = px.line(
        pareto,
        x="Product Name",
        y="Cumulative Profit (%)",
        markers=True,
        title="Cumulative Gross Profit Contribution"
    )

    fig.update_traces(
        line_color="#8E65C5",
        line_width=3
    )

    fig.add_hline(
        y=80,
        line_dash="dash",
        line_color="#E67E22",
        annotation_text="80% Profit Threshold"
    )

    fig.update_layout(
        xaxis_tickangle=-35
    )

    st.plotly_chart(
        style_chart(fig, 420),
        use_container_width=True
    )

# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div style="
    background:#142B50;
    padding:18px;
    border-radius:12px;
    text-align:center;
    margin-top:35px;
">
    <p style="color:white; margin:0; font-size:13px;">
        🍬 <b>Nassau Candy Distributor</b><br>
        Product Profitability & Margin Analysis |
        Business Intelligence Dashboard
    </p>
    <p style="color:#AFC4DA; margin:7px 0 0 0; font-size:11px;">
        Data-driven insights for smarter business decisions
    </p>
</div>
""", unsafe_allow_html=True)
