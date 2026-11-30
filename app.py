
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Pune Air Quality Monitoring",
    page_icon="🌍",
    layout="wide"
)

# ==========================================
# 2. CUSTOM STYLING - MODERN LIGHT THEME
# ==========================================

st.markdown("""
<style>
@import url('https://googleapis.com');

/* =========================================
   1. DESIGN TOKENS (LIGHT MODE DEFAULT)
   ========================================= */
:root {
    --bg-canvas: #F8FAFC;
    --bg-surface: #FFFFFF;
    --bg-sidebar: #FFFFFF;
    --bg-header: rgba(248, 250, 252, 0.85);
    --bg-input: #FFFFFF;
    
    --text-primary: #0F172A;
    --text-secondary: #475569;
    --text-muted: #64748B;
    
    --border-subtle: #E2E8F0;
    --border-hover: #CBD5E1;
    
    --accent-primary: #4F46E5;
    --accent-hover: #4338CA;
    --accent-glow: rgba(79, 70, 229, 0.15);
    
    --card-shadow: 0 1px 3px rgba(15, 23, 42, 0.04), 0 1px 2px rgba(15, 23, 42, 0.02);
    --card-shadow-hover: 0 10px 25px -5px rgba(15, 23, 42, 0.07), 0 4px 10px -2px rgba(15, 23, 42, 0.03);
}

/* =========================================
   2. DARK MODE TOKENS (AUTO & MANUAL)
   ========================================= */
@media (prefers-color-scheme: dark) {
    :root {
        --bg-canvas: #0B0F19;        /* Deep Obsidian Canvas */
        --bg-surface: #131826;       /* Elevated Dark Slate Card */
        --bg-sidebar: #0F1420;
        --bg-header: rgba(11, 15, 25, 0.85);
        --bg-input: #1A2234;
        
        --text-primary: #F8FAFC;
        --text-secondary: #CBD5E1;
        --text-muted: #94A3B8;
        
        --border-subtle: #1E293B;
        --border-hover: #334155;
        
        --accent-primary: #6366F1;   /* Luminous Indigo for Dark UI */
        --accent-hover: #818CF8;
        --accent-glow: rgba(99, 102, 241, 0.25);
        
        --card-shadow: 0 4px 12px rgba(0, 0, 0, 0.4);
        --card-shadow-hover: 0 12px 28px -4px rgba(0, 0, 0, 0.6);
    }
}

/* Support Streamlit's Explicit Dark Theme Attribute */
[data-theme="dark"] {
    --bg-canvas: #0B0F19;
    --bg-surface: #131826;
    --bg-sidebar: #0F1420;
    --bg-header: rgba(11, 15, 25, 0.85);
    --bg-input: #1A2234;
    --text-primary: #F8FAFC;
    --text-secondary: #CBD5E1;
    --text-muted: #94A3B8;
    --border-subtle: #1E293B;
    --border-hover: #334155;
    --accent-primary: #6366F1;
    --accent-hover: #818CF8;
    --accent-glow: rgba(99, 102, 241, 0.25);
    --card-shadow: 0 4px 12px rgba(0, 0, 0, 0.4);
    --card-shadow-hover: 0 12px 28px -4px rgba(0, 0, 0, 0.6);
}

/* =========================================
   3. GLOBAL & LAYOUT STYLES
   ========================================= */
html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}

.stApp, [data-testid="stAppViewContainer"] {
    background-color: var(--bg-canvas);
    color: var(--text-primary);
    transition: background-color 0.25s ease, color 0.25s ease;
}

[data-testid="stHeader"] {
    background-color: var(--bg-header);
    backdrop-filter: blur(10px);
}

[data-testid="stSidebar"] {
    background-color: var(--bg-sidebar);
    border-right: 1px solid var(--border-subtle);
}

[data-testid="stSidebar"] * {
    color: var(--text-secondary) !important;
}

/* Typography */
h1, h2, h3 {
    color: var(--text-primary) !important;
    font-weight: 700;
    letter-spacing: -0.025em;
}

p, label, span {
    color: var(--text-secondary);
    line-height: 1.5;
}

/* =========================================
   4. CARDS & CONTAINERS
   ========================================= */
div[data-testid="stMetric"] {
    background-color: var(--bg-surface) !important;
    padding: 20px 24px;
    border-radius: 12px;
    border: 1px solid var(--border-subtle);
    box-shadow: var(--card-shadow);
    transition: transform 0.2s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.2s ease, border-color 0.2s ease;
}

div[data-testid="stMetric"]:hover {
    transform: translateY(-2px);
    box-shadow: var(--card-shadow-hover);
    border-color: var(--border-hover);
}

div[data-testid="stMetricLabel"] {
    color: var(--text-muted) !important;
    font-size: 0.82rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}

div[data-testid="stMetricValue"] {
    color: var(--text-primary) !important;
    font-weight: 700;
    font-size: 1.85rem;
    letter-spacing: -0.03em;
}

/* Custom Status Cards */
.status-card {
    background-color: var(--bg-surface);
    padding: 24px;
    border-radius: 12px;
    border: 1px solid var(--border-subtle);
    border-left: 4px solid var(--accent-primary);
    box-shadow: var(--card-shadow);
    margin-bottom: 16px;
    transition: all 0.2s ease;
}

.status-card:hover {
    box-shadow: var(--card-shadow-hover);
    border-color: var(--border-hover);
    border-left-color: var(--accent-hover);
}

.status-card h2 {
    color: var(--text-primary) !important;
    font-size: 1.25rem;
    margin-bottom: 4px;
}

.status-card h3 {
    color: var(--accent-primary) !important;
    font-size: 0.95rem;
    font-weight: 600;
}

.status-card p {
    color: var(--text-muted) !important;
    font-size: 0.9rem;
    margin-top: 8px;
}

/* =========================================
   5. FORM CONTROLS, TABLES & BUTTONS
   ========================================= */
div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    background-color: var(--bg-input) !important;
    border: 1px solid var(--border-subtle) !important;
    border-radius: 8px !important;
    color: var(--text-primary) !important;
    transition: border-color 0.15s ease, box-shadow 0.15s ease;
}

div[data-baseweb="select"] > div:focus-within,
div[data-baseweb="input"] > div:focus-within {
    border-color: var(--accent-primary) !important;
    box-shadow: 0 0 0 3px var(--accent-glow) !important;
}

[data-testid="stDataFrame"] {
    background-color: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: 12px;
    overflow: hidden;
    box-shadow: var(--card-shadow);
}

/* Primary & Download Buttons */
.stButton button, .stDownloadButton button {
    background-color: var(--accent-primary) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 0.55rem 1.25rem !important;
    font-weight: 600 !important;
    font-size: 0.9rem !important;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.15);
    transition: all 0.15s ease !important;
}

.stButton button:hover, .stDownloadButton button:hover {
    background-color: var(--accent-hover) !important;
    transform: translateY(-1px);
    box-shadow: 0 6px 16px var(--accent-glow) !important;
}

.stButton button:active, .stDownloadButton button:active {
    transform: translateY(0px);
}

/* Dividers & Captions */
hr {
    border: none;
    border-top: 1px solid var(--border-subtle);
    margin: 1.5rem 0;
}

.stCaption {
    color: var(--text-muted) !important;
    font-size: 0.8rem;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. POLLUTION STATUS FUNCTION
# ==========================================

def get_pollution_status(pm25):

    if pm25 <= 30:
        return "Good", "🟢"

    elif pm25 <= 60:
        return "Satisfactory", "🟡"

    elif pm25 <= 90:
        return "Moderate", "🟠"

    elif pm25 <= 120:
        return "Poor", "🔴"

    else:
        return "Very Poor", "🟣"


# ==========================================
# 4. LOAD SENSOR DATA
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "data" / "sensor_readings.csv"

st.title("🌍 Pune City Air Quality Monitoring")
st.caption("Environmental Monitoring and Analytics Dashboard")

st.divider()

if not CSV_FILE.exists():
    st.error("Sensor data file not found. Please run the sensor simulator.")
    st.stop()

df = pd.read_csv(CSV_FILE)

if df.empty:
    st.warning("No sensor readings available.")
    st.stop()

df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")

df = df.dropna(subset=["timestamp", "pm25", "pm10"])

if df.empty:
    st.warning("No valid sensor readings available.")
    st.stop()


# ==========================================
# 5. SIDEBAR FILTERS
# ==========================================

st.sidebar.title("⚙️ Dashboard Filters")

st.sidebar.subheader("Location")

areas = ["All Areas"] + sorted(df["area"].dropna().unique().tolist())

selected_area = st.sidebar.selectbox(
    "Select Area",
    areas
)

st.sidebar.subheader("Date Range")

min_date = df["timestamp"].min().date()
max_date = df["timestamp"].max().date()

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

filtered_df = df.copy()

if selected_area != "All Areas":
    filtered_df = filtered_df[
        filtered_df["area"] == selected_area
    ]

if isinstance(date_range, (tuple, list)) and len(date_range) == 2:

    start_date, end_date = date_range

    filtered_df = filtered_df[
        (filtered_df["timestamp"].dt.date >= start_date) &
        (filtered_df["timestamp"].dt.date <= end_date)
    ]

if filtered_df.empty:
    st.warning("No readings found for the selected filters.")
    st.stop()


# ==========================================
# 6. KEY PERFORMANCE INDICATORS
# ==========================================

st.header("📊 Air Quality Overview")

total_readings = len(filtered_df)

avg_pm25 = filtered_df["pm25"].mean()
avg_pm10 = filtered_df["pm10"].mean()
avg_temp = filtered_df["temperature"].mean()
avg_humidity = filtered_df["humidity"].mean()

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Readings",
    f"{total_readings:,}"
)

col2.metric(
    "Average PM2.5",
    f"{avg_pm25:.2f} µg/m³"
)

col3.metric(
    "Average PM10",
    f"{avg_pm10:.2f} µg/m³"
)

col4.metric(
    "Average Temperature",
    f"{avg_temp:.1f} °C"
)

# ==========================================
# 7. POLLUTION STATUS
# ==========================================

st.divider()

st.header("🚦 Pollution Status")

status, emoji = get_pollution_status(avg_pm25)

status_col1, status_col2 = st.columns(2)

with status_col1:
    st.markdown(
        f"""
        <div class="status-card">
            <h3>{emoji} Overall PM2.5 Status</h3>
            <h2>{status}</h2>
            <p>Average PM2.5: {avg_pm25:.2f} µg/m³</p>
        </div>
        """,
        unsafe_allow_html=True
    )

with status_col2:
    st.markdown(
        f"""
        <div class="status-card">
            <h3>💧 Average Humidity</h3>
            <h2>{avg_humidity:.1f}%</h2>
            <p>Across selected sensor readings</p>
        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# 8. GRAPH STYLE
# ==========================================

CHART_COLORS = [
    "#3478C9",  # Blue
    "#16A085",  # Teal
    "#F39C5A",  # Orange
    "#8E7CC3",  # Purple
    "#E06C75"   # Coral
]

def style_chart(fig, height=360):
    fig.update_layout(
        template="plotly_white",
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Arial",
            size=13,
            color="#26364A"
        ),
        title=dict(
            font=dict(size=18, color="#172B4D"),
            x=0.02,
            xanchor="left"
        ),
        margin=dict(l=20, r=20, t=65, b=35),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="left",
            x=0
        ),
        xaxis=dict(
            showgrid=False,
            zeroline=False,
            linecolor="#DCE5EF"
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor="#E8EEF5",
            zeroline=False,
            linecolor="#DCE5EF"
        ),
        hoverlabel=dict(
            bgcolor="white",
            font_size=13,
            font_color="#172B4D"
        )
    )

    return fig


# ==========================================
# 9. PM2.5 AREA COMPARISON
# ==========================================

st.divider()
st.header("📍 Area-wise Pollution Analysis")

pm25_data = (
    filtered_df.groupby("area", as_index=False)["pm25"]
    .mean()
    .sort_values("pm25", ascending=True)
)

fig1 = px.bar(
    pm25_data,
    x="pm25",
    y="area",
    orientation="h",
    text="pm25",
    color="pm25",
    color_continuous_scale=[
        "#B8DDEB",
        "#5BA6D0",
        "#3478C9",
        "#244A7C"
    ],
    labels={
        "area": "Area",
        "pm25": "Average PM2.5 (µg/m³)"
    },
    title="Average PM2.5 by Location"
)

fig1.update_traces(
    texttemplate="%{text:.1f}",
    textposition="outside",
    marker_line_width=0,
    cliponaxis=False,
    hovertemplate="<b>%{y}</b><br>PM2.5: %{x:.1f} µg/m³<extra></extra>"
)

fig1.update_layout(
    coloraxis_showscale=False,
    xaxis_title="PM2.5 (µg/m³)",
    yaxis_title="",
    yaxis=dict(
        categoryorder="total ascending",
        showgrid=False
    )
)

style_chart(fig1, 350)

st.plotly_chart(
    fig1,
    use_container_width=True,
    config={"displayModeBar": False}
)


# ==========================================
# 10. PM10 AREA COMPARISON
# ==========================================

pm10_data = (
    filtered_df.groupby("area", as_index=False)["pm10"]
    .mean()
    .sort_values("pm10", ascending=True)
)

fig2 = px.bar(
    pm10_data,
    x="pm10",
    y="area",
    orientation="h",
    text="pm10",
    color="pm10",
    color_continuous_scale=[
        "#C7E8E0",
        "#69BFAE",
        "#16A085",
        "#126B5D"
    ],
    labels={
        "area": "Area",
        "pm10": "Average PM10 (µg/m³)"
    },
    title="Average PM10 by Location"
)

fig2.update_traces(
    texttemplate="%{text:.1f}",
    textposition="outside",
    marker_line_width=0,
    cliponaxis=False,
    hovertemplate="<b>%{y}</b><br>PM10: %{x:.1f} µg/m³<extra></extra>"
)

fig2.update_layout(
    coloraxis_showscale=False,
    xaxis_title="PM10 (µg/m³)",
    yaxis_title="",
    yaxis=dict(
        categoryorder="total ascending",
        showgrid=False
    )
)

style_chart(fig2, 350)

st.plotly_chart(
    fig2,
    use_container_width=True,
    config={"displayModeBar": False}
)


# ==========================================
# 11. PM2.5 TREND OVER TIME
# ==========================================

st.divider()
st.header("📈 Pollution Trend")

# Group readings into one-minute averages
trend_data = (
    filtered_df
    .set_index("timestamp")
    .groupby("area")["pm25"]
    .resample("1min")
    .mean()
    .reset_index()
    .dropna()
    .sort_values("timestamp")
)

fig3 = px.line(
    trend_data,
    x="timestamp",
    y="pm25",
    color="area",
    color_discrete_sequence=CHART_COLORS,
    markers=True,
    labels={
        "timestamp": "Time",
        "pm25": "PM2.5 (µg/m³)",
        "area": "Location"
    },
    title="PM2.5 Changes Over Time"
)

fig3.update_traces(
    line=dict(width=3),
    marker=dict(size=6),
    hovertemplate=(
        "<b>%{fullData.name}</b><br>"
        "Time: %{x|%H:%M}<br>"
        "PM2.5: %{y:.1f} µg/m³"
        "<extra></extra>"
    )
)

fig3.update_layout(
    xaxis_title="Time",
    yaxis_title="PM2.5 (µg/m³)"
)

style_chart(fig3, 420)

st.plotly_chart(
    fig3,
    use_container_width=True,
    config={"displayModeBar": False}
)


# ==========================================
# 12. TEMPERATURE AND HUMIDITY
# ==========================================

st.divider()
st.header("🌡️ Environmental Conditions")

environment_data = (
    filtered_df.groupby("area", as_index=False)
    .agg(
        temperature=("temperature", "mean"),
        humidity=("humidity", "mean")
    )
    .sort_values("area")
)

temp_col, humidity_col = st.columns(2)

with temp_col:

    fig4 = px.bar(
        environment_data,
        x="area",
        y="temperature",
        color_discrete_sequence=["#F39C5A"],
        text="temperature",
        title="Average Temperature",
        labels={
            "area": "Location",
            "temperature": "Temperature (°C)"
        }
    )

    fig4.update_traces(
        texttemplate="%{text:.1f}°",
        textposition="outside",
        marker_line_width=0,
        hovertemplate="<b>%{x}</b><br>Temperature: %{y:.1f} °C<extra></extra>"
    )

    fig4.update_layout(
        xaxis_title="",
        yaxis_title="Temperature (°C)",
        yaxis_rangemode="tozero"
    )

    style_chart(fig4, 340)

    st.plotly_chart(
        fig4,
        use_container_width=True,
        config={"displayModeBar": False}
    )


with humidity_col:

    fig5 = px.bar(
        environment_data,
        x="area",
        y="humidity",
        color_discrete_sequence=["#5BA6D0"],
        text="humidity",
        title="Average Humidity",
        labels={
            "area": "Location",
            "humidity": "Humidity (%)"
        }
    )

    fig5.update_traces(
        texttemplate="%{text:.1f}%",
        textposition="outside",
        marker_line_width=0,
        hovertemplate="<b>%{x}</b><br>Humidity: %{y:.1f}%<extra></extra>"
    )

    fig5.update_layout(
        xaxis_title="",
        yaxis_title="Humidity (%)",
        yaxis_rangemode="tozero"
    )

    style_chart(fig5, 340)

    st.plotly_chart(
        fig5,
        use_container_width=True,
        config={"displayModeBar": False}
    )



# ==========================================
# 12. SENSOR DATA TABLE
# ==========================================

st.divider()

st.header("📋 Sensor Readings")

st.write(
    f"Displaying {len(filtered_df)} readings for the selected filters."
)

st.dataframe(
    filtered_df.sort_values(
        "timestamp",
        ascending=False
    ),
    use_container_width=True,
    hide_index=True
)


# ==========================================
# 13. DOWNLOAD SENSOR DATA
# ==========================================

st.divider()

st.header("📥 Export Data")

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Sensor Readings (CSV)",
    data=csv_data,
    file_name="pune_air_quality_readings.csv",
    mime="text/csv"
)


# ==========================================
# 14. FOOTER
# ==========================================

st.divider()

st.caption(
    "Pune City Air Quality Monitoring System | MSc Computer Science Project"
)

st.caption(
    "Disclaimer: All sensor readings are simulated for academic demonstration. "
    "Pollution status uses simplified PM2.5 bands and is not an official CPCB AQI."
)
