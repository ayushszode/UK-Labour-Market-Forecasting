from __future__ import annotations

from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


st.set_page_config(
    page_title="UK Labour Market Forecasting & Workforce Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- Premium visual theme ----------
px.defaults.template = "plotly_white"
px.defaults.color_discrete_sequence = [
    "#2F6BFF", "#10B981", "#F59E0B", "#8B5CF6", "#EF4444", "#06B6D4"
]

st.markdown(
    """
    <style>
    :root {
        --navy-950:#071426;
        --navy-900:#0B1F38;
        --navy-800:#12365D;
        --blue:#2F6BFF;
        --blue-soft:#EAF0FF;
        --teal:#10B981;
        --gold:#F59E0B;
        --ink:#10243E;
        --muted:#66758A;
        --line:#E3EAF3;
        --canvas:#F4F7FB;
        --card:#FFFFFF;
    }
    html, body, [class*="css"] {font-family: Inter, ui-sans-serif, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;}
    .stApp {
        background:
            radial-gradient(circle at 88% 2%, rgba(47,107,255,.08), transparent 24rem),
            linear-gradient(180deg, #F4F7FB 0%, #FAFCFF 42%, #FFFFFF 100%);
        color: var(--ink);
    }
    .block-container {
        padding-top: 1.05rem;
        padding-bottom: 2.4rem;
        max-width: 1540px;
    }
    #MainMenu, footer {visibility:hidden;}

    /* HERO */
    .hero {
        position: relative;
        overflow: hidden;
        background: linear-gradient(125deg, #07182D 0%, #0F3157 48%, #1D5A8E 100%);
        border-radius: 24px;
        padding: 1.65rem 1.8rem 1.55rem 1.8rem;
        color: white;
        margin-bottom: 1.15rem;
        box-shadow: 0 18px 50px rgba(10,31,57,.18);
        border: 1px solid rgba(255,255,255,.08);
    }
    .hero:after {
        content:"";
        position:absolute;
        width:310px;height:310px;border-radius:50%;
        right:-95px;top:-155px;
        background: radial-gradient(circle, rgba(72,149,239,.40), rgba(72,149,239,0));
        pointer-events:none;
    }
    .hero-kicker {
        display:inline-flex;align-items:center;gap:.45rem;
        font-size:.78rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;
        color:#BFD8F4;margin-bottom:.62rem;
    }
    .hero-dot {width:8px;height:8px;border-radius:999px;background:#4ADE80;box-shadow:0 0 0 5px rgba(74,222,128,.12);}
    .hero h1 {margin:0;font-size:2.18rem;line-height:1.13;color:white;letter-spacing:-.035em;max-width:1060px;}
    .hero p {margin:.55rem 0 0;color:#D5E4F3;font-size:1.02rem;max-width:980px;}
    .hero-pills {display:flex;flex-wrap:wrap;gap:.5rem;margin-top:1rem;}
    .status-pill {
        display:inline-block;padding:.38rem .72rem;border-radius:999px;
        background:rgba(255,255,255,.10);border:1px solid rgba(255,255,255,.16);
        color:#F3F8FD;font-size:.82rem;font-weight:600;
        backdrop-filter: blur(6px);
    }

    /* PAGE TITLE */
    .page-head {display:flex;align-items:flex-end;justify-content:space-between;gap:1rem;margin:.45rem 0 1rem;}
    .page-eyebrow {font-size:.72rem;text-transform:uppercase;letter-spacing:.10em;font-weight:800;color:#2F6BFF;margin-bottom:.22rem;}
    .page-title {font-size:1.62rem;font-weight:800;letter-spacing:-.025em;color:#10243E;margin:0;}
    .page-subtitle {margin:.28rem 0 0;color:#718096;font-size:.92rem;}

    /* METRICS */
    div[data-testid="stMetric"] {
        position:relative;
        background:rgba(255,255,255,.96);
        border:1px solid var(--line);
        border-radius:18px;
        padding:1rem 1.05rem .95rem;
        box-shadow:0 8px 24px rgba(16,36,62,.055);
        min-height:112px;
        transition:transform .16s ease, box-shadow .16s ease;
        overflow:hidden;
    }
    div[data-testid="stMetric"]:before {
        content:"";position:absolute;left:0;right:0;top:0;height:3px;
        background:linear-gradient(90deg,#2F6BFF,#10B981);
    }
    div[data-testid="stMetric"]:hover {transform:translateY(-2px);box-shadow:0 12px 28px rgba(16,36,62,.085);}
    div[data-testid="stMetricLabel"] {color:#6C7A8D;font-weight:650;font-size:.84rem;}
    div[data-testid="stMetricValue"] {color:#10243E;font-weight:800;letter-spacing:-.025em;}
    div[data-testid="stMetricDelta"] {font-weight:700;}

    /* CARDS / CALLOUTS */
    .insight-box, .success-box, .warning-box {
        border-radius:14px;padding:.92rem 1rem;margin:.55rem 0 1rem;
        box-shadow:0 4px 14px rgba(16,36,62,.035);
    }
    .insight-box {background:linear-gradient(90deg,#EEF4FF,#F7FAFF);border:1px solid #D9E5FF;border-left:4px solid #2F6BFF;color:#183A63;}
    .success-box {background:linear-gradient(90deg,#ECFDF5,#F7FFFB);border:1px solid #CFEEDD;border-left:4px solid #10B981;color:#15563F;}
    .warning-box {background:#FFF9EC;border:1px solid #FCE3A4;border-left:4px solid #F59E0B;color:#6B4B06;}
    .mini-grid {display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.75rem;margin:.2rem 0 1rem;}
    .mini-card {background:#fff;border:1px solid var(--line);border-radius:16px;padding:.95rem 1rem;box-shadow:0 6px 18px rgba(16,36,62,.04);}
    .mini-label {font-size:.74rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#8090A3;margin-bottom:.28rem;}
    .mini-value {font-size:1.24rem;font-weight:850;color:#10243E;line-height:1.15;}
    .mini-note {font-size:.80rem;color:#718096;margin-top:.25rem;}

    .forecast-card {
        position:relative;background:#fff;border:1px solid var(--line);border-radius:20px;
        padding:1.08rem 1.18rem;min-height:154px;box-shadow:0 9px 26px rgba(16,36,62,.06);overflow:hidden;
    }
    .forecast-card:after {content:"";position:absolute;left:0;right:0;bottom:0;height:4px;background:linear-gradient(90deg,#2F6BFF,#10B981);}
    .forecast-card .label {color:#748398;font-size:.78rem;font-weight:750;text-transform:uppercase;letter-spacing:.05em;margin-bottom:.26rem;}
    .forecast-card .value {color:#10243E;font-size:2.35rem;font-weight:850;line-height:1.04;letter-spacing:-.04em;}
    .forecast-card .date {color:#6D7C90;font-size:.87rem;margin-top:.42rem;}
    .arrow-card {display:flex;align-items:center;justify-content:center;height:150px;font-size:2.3rem;color:#2F6BFF;font-weight:800;}
    .model-winner {background:linear-gradient(135deg,#EAFBF3,#F8FFFB);border:1px solid #CBEBD9;border-radius:18px;padding:1rem 1.1rem;margin-bottom:.9rem;box-shadow:0 8px 22px rgba(16,185,129,.07);}
    .small-note {color:#64748B;font-size:.86rem;}

    /* PIPELINE */
    .pipeline {display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:.55rem;margin:.5rem 0 1.1rem;}
    .pipe-step {position:relative;background:#fff;border:1px solid var(--line);border-radius:14px;padding:.78rem .72rem;min-height:92px;box-shadow:0 5px 16px rgba(16,36,62,.035);}
    .pipe-no {font-size:.69rem;font-weight:850;color:#2F6BFF;text-transform:uppercase;letter-spacing:.08em;}
    .pipe-title {font-size:.86rem;font-weight:800;color:#17324F;margin-top:.3rem;line-height:1.22;}
    .pipe-step:not(:last-child):after {content:"→";position:absolute;right:-.47rem;top:36%;z-index:3;color:#7F9CC7;font-weight:900;background:#F4F7FB;border-radius:99px;padding:0 .08rem;}

    /* CONTROLS */
    div[data-baseweb="select"] > div {border-radius:12px !important;border-color:#DCE5EF !important;background:#fff !important;}
    .stDownloadButton button {border-radius:12px;border:0;background:linear-gradient(90deg,#1F5EFF,#2F75FF);color:#fff;font-weight:750;padding:.58rem .9rem;box-shadow:0 7px 18px rgba(47,107,255,.18);}
    .stDownloadButton button:hover {color:#fff;border:0;transform:translateY(-1px);}
    div[data-testid="stDataFrame"] {border:1px solid var(--line);border-radius:14px;overflow:hidden;box-shadow:0 5px 16px rgba(16,36,62,.035);}
    details {background:#fff;border:1px solid var(--line);border-radius:14px !important;}

    /* SIDEBAR */
    section[data-testid="stSidebar"] {background:linear-gradient(180deg,#07182D 0%,#0B2745 58%,#103A62 100%);border-right:1px solid rgba(255,255,255,.06);}
    section[data-testid="stSidebar"] * {color:#F4F8FC;}
    section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {color:#D8E5F1;}
    section[data-testid="stSidebar"] div[role="radiogroup"] label {border-radius:11px;padding:.42rem .48rem;margin:.10rem 0;transition:background .15s ease;}
    section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {background:rgba(255,255,255,.07);}
    section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {background:rgba(47,107,255,.28);border:1px solid rgba(120,166,255,.28);}
    .side-brand {padding:.2rem .1rem .75rem;}
    .side-brand-title {font-size:1.0rem;font-weight:850;color:#fff;line-height:1.25;}
    .side-brand-sub {font-size:.76rem;color:#AFC7DD;margin-top:.24rem;}
    .side-status {display:inline-flex;align-items:center;gap:.4rem;margin-top:.55rem;font-size:.72rem;font-weight:700;color:#CFF7DF;background:rgba(16,185,129,.12);border:1px solid rgba(16,185,129,.25);padding:.28rem .48rem;border-radius:999px;}
    .side-dot {width:7px;height:7px;background:#4ADE80;border-radius:50%;}

    h2,h3 {color:#17324F;letter-spacing:-.018em;}
    hr {border-color:#E7EDF5;}
    @media (max-width: 980px) {
        .mini-grid {grid-template-columns:1fr;}
        .pipeline {grid-template-columns:repeat(2,minmax(0,1fr));}
        .pipe-step:after {display:none;}
        .hero h1 {font-size:1.75rem;}
    }
    </style>
    """,
    unsafe_allow_html=True,
)



def find_project_root() -> Path:
    """Find the project root when app.py is stored inside Dashboard."""
    app_path = Path(__file__).resolve()
    expected_root = app_path.parent.parent

    required = (
        expected_root
        / "Data"
        / "Integrated Data"
        / "uk_labour_market_integrated_quarterly.csv"
    )
    if required.exists():
        return expected_root

    for candidate in [app_path.parent, *app_path.parents]:
        required = (
            candidate
            / "Data"
            / "Integrated Data"
            / "uk_labour_market_integrated_quarterly.csv"
        )
        if required.exists():
            return candidate

    raise FileNotFoundError(
        "Project data could not be found. Keep app.py inside the "
        "UK_Labour_Market_Project/Dashboard folder."
    )


PROJECT_ROOT = find_project_root()
INTEGRATED_PATH = (
    PROJECT_ROOT
    / "Data"
    / "Integrated Data"
    / "uk_labour_market_integrated_quarterly.csv"
)
MODELLING_TABLES = PROJECT_ROOT / "Results" / "Tables" / "Modelling"
TESTING_DIR = PROJECT_ROOT / "Results" / "Testing"


@st.cache_data
def load_data() -> dict[str, pd.DataFrame]:
    integrated = pd.read_csv(
        INTEGRATED_PATH,
        parse_dates=["reference_start", "reference_end"],
    )

    latest_forecasts = pd.read_csv(
        MODELLING_TABLES / "latest_next_quarter_forecasts.csv",
        parse_dates=["reference_end", "target_reference_end"],
    )

    validation_metrics = pd.read_csv(
        MODELLING_TABLES / "model_validation_metrics.csv"
    )

    test_metrics = pd.read_csv(
        MODELLING_TABLES / "model_test_metrics.csv"
    )

    regional_mae = pd.read_csv(
        MODELLING_TABLES / "regional_test_mae.csv"
    )

    test_predictions = pd.read_csv(
        MODELLING_TABLES / "test_predictions.csv",
        parse_dates=["reference_end", "target_reference_end"],
    )

    technical_tests = pd.DataFrame()
    test_path = TESTING_DIR / "technical_test_results.csv"
    if test_path.exists():
        technical_tests = pd.read_csv(test_path)

    return {
        "integrated": integrated,
        "latest_forecasts": latest_forecasts,
        "validation_metrics": validation_metrics,
        "test_metrics": test_metrics,
        "regional_mae": regional_mae,
        "test_predictions": test_predictions,
        "technical_tests": technical_tests,
    }


try:
    data = load_data()
except (FileNotFoundError, pd.errors.EmptyDataError) as exc:
    st.error(str(exc))
    st.stop()


integrated = data["integrated"]
latest_forecasts = data["latest_forecasts"]
validation_metrics = data["validation_metrics"]
test_metrics = data["test_metrics"]
regional_mae = data["regional_mae"]
test_predictions = data["test_predictions"]
technical_tests = data["technical_tests"]

selected_model = str(latest_forecasts["selected_model"].iloc[0])
latest_period = integrated["reference_end"].max()
forecast_date = latest_forecasts["target_reference_end"].max()
latest_uk = integrated[
    (integrated["region_name"] == "United Kingdom")
    & (integrated["reference_end"] == latest_period)
]

test_mae_row = test_metrics[
    test_metrics.iloc[:, 0].astype(str) == selected_model
]
if test_mae_row.empty:
    test_mae = float(test_metrics["MAE"].iloc[0])
else:
    test_mae = float(test_mae_row["MAE"].iloc[0])

# Work out formal test status without relying on one exact CSV schema.
tests_total = len(technical_tests)
tests_passed = 0
if not technical_tests.empty:
    status_col = next(
        (c for c in technical_tests.columns if c.lower() == "status"),
        None,
    )
    if status_col:
        tests_passed = int(
            technical_tests[status_col].astype(str).str.upper().eq("PASS").sum()
        )



def page_header(title: str, subtitle: str, eyebrow: str = "Analytics workspace") -> None:
    st.markdown(
        f"""
        <div class="page-head">
          <div>
            <div class="page-eyebrow">{eyebrow}</div>
            <div class="page-title">{title}</div>
            <div class="page-subtitle">{subtitle}</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def polish_chart(fig: go.Figure, *, height: int | None = None) -> go.Figure:
    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, Arial, sans-serif", color="#425466", size=12),
        hoverlabel=dict(bgcolor="#0B1F38", font_color="white", bordercolor="#0B1F38"),
        legend=dict(bgcolor="rgba(255,255,255,.82)", bordercolor="#E5EBF2", borderwidth=1),
    )
    if height:
        fig.update_layout(height=height)
    fig.update_xaxes(showgrid=True, gridcolor="#EDF2F7", zeroline=False, linecolor="#DDE5EE")
    fig.update_yaxes(showgrid=True, gridcolor="#EDF2F7", zeroline=False, linecolor="#DDE5EE")
    return fig


st.markdown(
    f"""
    <div class="hero">
      <div class="hero-kicker"><span class="hero-dot"></span> MSc Data Science & AI • ONS Labour Market Intelligence</div>
      <h1>UK Labour Market Forecasting & Workforce Analytics</h1>
      <p>An interactive decision-support dashboard for exploring regional labour-market conditions, comparing forecasting models and communicating next-quarter unemployment outlooks.</p>
      <div class="hero-pills">
        <span class="status-pill">Latest observation · {latest_period.strftime('%b %Y')}</span>
        <span class="status-pill">Forecast horizon · {forecast_date.strftime('%b %Y')}</span>
        <span class="status-pill">Selected model · {selected_model}</span>
        <span class="status-pill">Held-out MAE · {test_mae:.3f}</span>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.sidebar.markdown(
    """
    <div class="side-brand">
      <div class="side-brand-title">Labour Market Intelligence</div>
      <div class="side-brand-sub">Forecasting & workforce analytics</div>
      <div class="side-status"><span class="side-dot"></span> System verified</div>
    </div>
    """,
    unsafe_allow_html=True,
)

page = st.sidebar.radio(
    "Navigate",
    [
        "Overview",
        "Regional Trends",
        "Latest Forecasts",
        "Model Evaluation",
        "Data Quality and Method",
    ],
)

st.sidebar.markdown("---")
st.sidebar.markdown("### Project snapshot")
st.sidebar.write(f"**Selected model:** {selected_model}")
st.sidebar.write(f"**Latest observed:** {latest_period.strftime('%d %b %Y')}")
st.sidebar.write(f"**Forecast target:** {forecast_date.strftime('%d %b %Y')}")
st.sidebar.write(f"**Held-out test MAE:** {test_mae:.3f} points")
if tests_total:
    st.sidebar.write(f"**Technical tests:** {tests_passed}/{tests_total} passed")
st.sidebar.caption(
    "Academic decision-support prototype • Official ONS data • Forecasts are estimates, not guaranteed outcomes."
)


if page == "Overview":
    page_header("Executive Overview", "A concise view of coverage, current labour-market conditions and model performance.", "Dashboard overview")

    metric_1, metric_2, metric_3, metric_4, metric_5 = st.columns(5)

    metric_1.metric("Quarter periods", f"{integrated['reference_end'].nunique()}")
    metric_2.metric("Geographies", f"{integrated['region_name'].nunique()}")
    metric_3.metric("Integrated rows", f"{len(integrated)}")
    metric_4.metric(
        "Latest UK unemployment",
        (
            f"{latest_uk['unemployment_rate'].iloc[0]:.2f}%"
            if not latest_uk.empty
            else "Unavailable"
        ),
    )
    metric_5.metric("Selected-model test MAE", f"{test_mae:.3f}")

    latest_english = integrated[
        (integrated["reference_end"] == latest_period)
        & (integrated["geography_level"] == "English Region")
    ][["region_name", "unemployment_rate"]].dropna()
    highest_row = latest_english.loc[latest_english["unemployment_rate"].idxmax()]
    lowest_row = latest_english.loc[latest_english["unemployment_rate"].idxmin()]

    st.markdown(
        f"""
        <div class="insight-box">
        <b>Decision-support purpose:</b> this system combines official ONS labour-market data, benchmarks five forecasting approaches using chronological validation, evaluates the selected model on a held-out test period, and publishes next-quarter regional unemployment forecasts for <b>{forecast_date.strftime('%B %Y')}</b>.
        </div>
        <div class="mini-grid">
          <div class="mini-card">
            <div class="mini-label">Highest regional unemployment</div>
            <div class="mini-value">{highest_row['region_name']} · {highest_row['unemployment_rate']:.2f}%</div>
            <div class="mini-note">Latest English-region observation</div>
          </div>
          <div class="mini-card">
            <div class="mini-label">Lowest regional unemployment</div>
            <div class="mini-value">{lowest_row['region_name']} · {lowest_row['unemployment_rate']:.2f}%</div>
            <div class="mini-note">Latest English-region observation</div>
          </div>
          <div class="mini-card">
            <div class="mini-label">Forecasting status</div>
            <div class="mini-value">{selected_model}</div>
            <div class="mini-note">Selected by lowest validation MAE</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    left, right = st.columns([1.45, 1])

    with left:
        st.subheader("United Kingdom labour-market trend")
        uk_history = integrated[
            integrated["region_name"] == "United Kingdom"
        ].sort_values("reference_end")

        uk_long = uk_history.melt(
            id_vars=["reference_end"],
            value_vars=[
                "unemployment_rate",
                "employment_rate",
                "inactivity_rate",
            ],
            var_name="Measure",
            value_name="Rate",
        )

        uk_long["Measure"] = uk_long["Measure"].replace(
            {
                "unemployment_rate": "Unemployment rate",
                "employment_rate": "Employment rate",
                "inactivity_rate": "Inactivity rate",
            }
        )

        figure = px.line(
            uk_long,
            x="reference_end",
            y="Rate",
            color="Measure",
            labels={"reference_end": "Quarter", "Rate": "Rate (%)"},
        )
        figure.update_layout(
            legend_title_text="",
            margin=dict(l=10, r=10, t=20, b=10),
            hovermode="x unified",
        )
        polish_chart(figure, height=430)
        polish_chart(figure, height=470)
    st.plotly_chart(figure, width="stretch")

    with right:
        st.subheader("Latest English regional unemployment")
        latest_regions = integrated[
            (integrated["reference_end"] == latest_period)
            & (integrated["geography_level"] == "English Region")
        ][["region_name", "unemployment_rate"]].sort_values(
            "unemployment_rate", ascending=False
        )

        figure = px.bar(
            latest_regions,
            x="unemployment_rate",
            y="region_name",
            orientation="h",
            text="unemployment_rate",
            labels={
                "unemployment_rate": "Unemployment rate (%)",
                "region_name": "Region",
            },
        )
        figure.update_traces(texttemplate="%{text:.2f}%", textposition="outside", cliponaxis=False)
        max_region_rate = float(latest_regions["unemployment_rate"].max())
        figure.update_layout(
            yaxis={"categoryorder": "total ascending"},
            xaxis={"range": [0, max_region_rate * 1.16]},
            margin=dict(l=10, r=30, t=20, b=10),
            showlegend=False,
        )
        polish_chart(figure, height=430)
        polish_chart(figure, height=470)
    st.plotly_chart(figure, width="stretch")


elif page == "Regional Trends":
    page_header("Regional Trends", "Explore how unemployment, employment, inactivity and earnings evolve across UK geographies.", "Historical analysis")

    regions = sorted(integrated["region_name"].dropna().unique())
    default_region = regions.index("United Kingdom") if "United Kingdom" in regions else 0

    selected_region = st.selectbox("Select a geography", regions, index=default_region)

    region_data = integrated[
        integrated["region_name"] == selected_region
    ].sort_values("reference_end")

    latest_record = region_data.tail(1).iloc[0]
    previous_record = region_data.tail(2).iloc[0] if len(region_data) >= 2 else None

    def quarter_delta(column: str) -> float | None:
        if previous_record is None:
            return None
        current = latest_record.get(column)
        previous = previous_record.get(column)
        if pd.isna(current) or pd.isna(previous):
            return None
        return float(current - previous)

    m1, m2, m3, m4 = st.columns(4)
    u_delta = quarter_delta("unemployment_rate")
    e_delta = quarter_delta("employment_rate")
    i_delta = quarter_delta("inactivity_rate")
    w_delta = quarter_delta("mean_gross_weekly_earnings_gbp")
    m1.metric("Latest unemployment", f"{latest_record['unemployment_rate']:.2f}%", f"{u_delta:+.2f} pp vs prior qtr" if u_delta is not None else None, delta_color="inverse")
    m2.metric("Employment rate", f"{latest_record['employment_rate']:.2f}%", f"{e_delta:+.2f} pp vs prior qtr" if e_delta is not None else None)
    m3.metric("Inactivity rate", f"{latest_record['inactivity_rate']:.2f}%", f"{i_delta:+.2f} pp vs prior qtr" if i_delta is not None else None, delta_color="inverse")
    earnings_value = latest_record.get("mean_gross_weekly_earnings_gbp")
    m4.metric(
        "Weekly earnings",
        f"£{earnings_value:,.2f}" if pd.notna(earnings_value) else "Unavailable",
        f"£{w_delta:+,.2f} vs prior qtr" if w_delta is not None else None,
    )

    measure_options = {
        "Unemployment rate": "unemployment_rate",
        "Employment rate": "employment_rate",
        "Inactivity rate": "inactivity_rate",
        "Weekly earnings": "mean_gross_weekly_earnings_gbp",
        "UK manufacturing vacancies": "uk_manufacturing_vacancies_thousands",
    }

    selected_measures = st.multiselect(
        "Measures to display",
        list(measure_options),
        default=[
            "Unemployment rate",
            "Employment rate",
            "Inactivity rate",
        ],
        key="regional_trend_measures_v2",
    )

    if not selected_measures:
        st.info("Select at least one measure.")
    else:
        value_columns = [measure_options[name] for name in selected_measures]
        chart_data = region_data.melt(
            id_vars=["reference_end"],
            value_vars=value_columns,
            var_name="Measure",
            value_name="Value",
        )
        reverse_labels = {column: label for label, column in measure_options.items()}
        chart_data["Measure"] = chart_data["Measure"].map(reverse_labels)

        figure = px.line(
            chart_data,
            x="reference_end",
            y="Value",
            color="Measure",
            labels={"reference_end": "Quarter", "Value": "Value"},
        )
        figure.update_layout(
            legend_title_text="",
            margin=dict(l=10, r=10, t=20, b=10),
            hovermode="x unified",
        )
        polish_chart(figure, height=430)
        polish_chart(figure, height=470)
    st.plotly_chart(figure, width="stretch")

    st.caption(
        "VACS02 is a UK-wide manufacturing vacancy series. It is shown only as national context, not as a regional vacancy measure."
    )


elif page == "Latest Forecasts":
    page_header("Latest Next-Quarter Forecasts", "Inspect the latest observation, the June 2026 outlook and cross-region forecast comparisons.", "Forecasting output")

    forecast_regions = sorted(latest_forecasts["region_name"].dropna().unique())
    default_forecast_region = (
        forecast_regions.index("London") if "London" in forecast_regions else 0
    )
    selected_forecast_region = st.selectbox(
        "Select a geography to inspect",
        forecast_regions,
        index=default_forecast_region,
    )

    row = latest_forecasts[
        latest_forecasts["region_name"] == selected_forecast_region
    ].iloc[0]

    col_current, col_arrow, col_forecast, col_model = st.columns([1, .25, 1, 1.15])

    with col_current:
        st.markdown(
            f"""
            <div class="forecast-card">
              <div class="label">Latest observed unemployment</div>
              <div class="value">{row['unemployment_rate_t']:.2f}%</div>
              <div class="date">{pd.Timestamp(row['reference_end']).strftime('%d %B %Y')}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col_arrow:
        st.markdown('<div class="arrow-card">→</div>', unsafe_allow_html=True)

    with col_forecast:
        st.markdown(
            f"""
            <div class="forecast-card">
              <div class="label">Next-quarter forecast</div>
              <div class="value">{row['forecast_unemployment_rate']:.2f}%</div>
              <div class="date">{pd.Timestamp(row['target_reference_end']).strftime('%d %B %Y')}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col_model:
        st.markdown(
            f"""
            <div class="forecast-card">
              <div class="label">Selected forecasting model</div>
              <div style="font-size:1.35rem;font-weight:700;color:#102a43;margin-top:.35rem;">{selected_model}</div>
              <div class="date">Chosen using the lowest chronological validation MAE</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    if selected_model == "Persistence Baseline":
        st.markdown(
            """
            <div class="insight-box">
            <b>How to read this forecast:</b> the Persistence Baseline assumes the next-quarter unemployment rate is equal to the latest observed rate. A zero forecast change is therefore expected, not an error.
            </div>
            """,
            unsafe_allow_html=True,
        )

    highest_forecast = latest_forecasts.loc[latest_forecasts["forecast_unemployment_rate"].idxmax()]
    lowest_forecast = latest_forecasts.loc[latest_forecasts["forecast_unemployment_rate"].idxmin()]
    st.markdown(
        f"""
        <div class="mini-grid">
          <div class="mini-card"><div class="mini-label">Highest forecast</div><div class="mini-value">{highest_forecast['region_name']} · {highest_forecast['forecast_unemployment_rate']:.2f}%</div><div class="mini-note">Across all 15 geographies</div></div>
          <div class="mini-card"><div class="mini-label">Lowest forecast</div><div class="mini-value">{lowest_forecast['region_name']} · {lowest_forecast['forecast_unemployment_rate']:.2f}%</div><div class="mini-note">Across all 15 geographies</div></div>
          <div class="mini-card"><div class="mini-label">Selected geography change</div><div class="mini-value">{row['forecast_change']:+.2f} pp</div><div class="mini-note">{selected_forecast_region}: latest → next quarter</div></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    chart_forecasts = latest_forecasts.copy().sort_values(
        "forecast_unemployment_rate", ascending=False
    )
    chart_forecasts["Forecast"] = chart_forecasts["forecast_unemployment_rate"].round(2)

    st.subheader("Forecast comparison across all geographies")
    figure = px.bar(
        chart_forecasts,
        x="forecast_unemployment_rate",
        y="region_name",
        orientation="h",
        text="Forecast",
        labels={
            "forecast_unemployment_rate": "Forecast unemployment rate (%)",
            "region_name": "Geography",
        },
    )
    figure.update_traces(texttemplate="%{text:.2f}%", textposition="outside", cliponaxis=False)
    max_forecast_rate = float(chart_forecasts["forecast_unemployment_rate"].max())
    figure.update_layout(
        yaxis={"categoryorder": "total ascending"},
        xaxis={"range": [0, max_forecast_rate * 1.16]},
        margin=dict(l=10, r=30, t=20, b=10),
        showlegend=False,
    )
    polish_chart(figure, height=470)
    st.plotly_chart(figure, width="stretch")

    st.subheader("Forecast table")
    forecast_table = latest_forecasts[
        [
            "region_name",
            "geography_level",
            "unemployment_rate_t",
            "forecast_unemployment_rate",
            "forecast_change",
            "target_reference_end",
            "selected_model",
        ]
    ].copy()
    forecast_table = forecast_table.rename(
        columns={
            "region_name": "Geography",
            "geography_level": "Level",
            "unemployment_rate_t": "Latest rate (%)",
            "forecast_unemployment_rate": "Forecast rate (%)",
            "forecast_change": "Forecast change",
            "target_reference_end": "Forecast quarter",
            "selected_model": "Selected model",
        }
    )
    forecast_table["Latest rate (%)"] = forecast_table["Latest rate (%)"].round(2)
    forecast_table["Forecast rate (%)"] = forecast_table["Forecast rate (%)"].round(2)
    forecast_table["Forecast change"] = forecast_table["Forecast change"].round(2)
    forecast_table["Forecast quarter"] = pd.to_datetime(
        forecast_table["Forecast quarter"]
    ).dt.strftime("%d %b %Y")
    forecast_table = forecast_table.sort_values("Forecast rate (%)", ascending=False)

    st.dataframe(forecast_table, width="stretch", hide_index=True)

    st.download_button(
        "Download latest forecasts as CSV",
        latest_forecasts.to_csv(index=False).encode("utf-8"),
        file_name="latest_next_quarter_forecasts.csv",
        mime="text/csv",
    )


elif page == "Model Evaluation":
    page_header("Model Evaluation", "Compare validation performance and inspect held-out test diagnostics for the selected forecasting approach.", "Model governance")

    validation_display = validation_metrics.copy()
    model_column = validation_display.columns[0]
    validation_display = validation_display.sort_values("MAE").reset_index(drop=True)
    winner = str(validation_display.iloc[0][model_column])
    winner_mae = float(validation_display.iloc[0]["MAE"])

    st.markdown(
        f"""
        <div class="model-winner">
        <b>Selected model: {winner}</b><br>
        Validation MAE: <b>{winner_mae:.3f}</b><br>
        <span class="small-note">The model was selected using chronological validation performance, not model complexity.</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    m1, m2, m3 = st.columns(3)
    m1.metric("Models compared", f"{len(validation_display)}")
    m2.metric("Winning validation MAE", f"{winner_mae:.3f}")
    m3.metric("Held-out test MAE", f"{test_mae:.3f}")

    st.subheader("Validation model leaderboard")
    validation_display["Selection"] = validation_display[model_column].apply(
        lambda model: "Selected model" if str(model) == winner else "Other model"
    )
    validation_figure = px.bar(
        validation_display,
        x=model_column,
        y="MAE",
        text="MAE",
        color="Selection",
        color_discrete_map={"Selected model": "#10B981", "Other model": "#B8C7DA"},
        labels={model_column: "Model", "MAE": "Validation MAE"},
    )
    validation_figure.update_traces(texttemplate="%{text:.3f}", textposition="outside")
    validation_figure.update_layout(showlegend=False)
    validation_figure.update_layout(margin=dict(l=10, r=10, t=20, b=10))
    polish_chart(validation_figure, height=420)
    st.plotly_chart(validation_figure, width="stretch")

    leaderboard = validation_display.drop(columns=["Selection"], errors="ignore").copy()
    leaderboard.insert(0, "Rank", range(1, len(leaderboard) + 1))
    st.dataframe(leaderboard, width="stretch", hide_index=True)

    st.subheader("Held-out test diagnostics")
    left, right = st.columns(2)

    with left:
        actual_prediction_figure = px.scatter(
            test_predictions,
            x="target_unemployment_rate_next_q",
            y="selected_model_prediction",
            hover_data=["region_name", "target_reference_end"],
            labels={
                "target_unemployment_rate_next_q": "Actual unemployment rate (%)",
                "selected_model_prediction": "Predicted unemployment rate (%)",
            },
        )
        minimum = min(
            test_predictions["target_unemployment_rate_next_q"].min(),
            test_predictions["selected_model_prediction"].min(),
        )
        maximum = max(
            test_predictions["target_unemployment_rate_next_q"].max(),
            test_predictions["selected_model_prediction"].max(),
        )
        actual_prediction_figure.add_shape(
            type="line",
            x0=minimum,
            y0=minimum,
            x1=maximum,
            y1=maximum,
            line={"dash": "dash"},
        )
        actual_prediction_figure.update_layout(margin=dict(l=10, r=10, t=20, b=10))
        polish_chart(actual_prediction_figure, height=430)
        st.plotly_chart(actual_prediction_figure, width="stretch")

    with right:
        regional_figure = px.bar(
            regional_mae.sort_values("MAE", ascending=False),
            x="MAE",
            y="region_name",
            orientation="h",
            text="MAE",
            labels={"MAE": "Test MAE", "region_name": "Region"},
        )
        regional_figure.update_traces(texttemplate="%{text:.3f}", textposition="outside")
        regional_figure.update_layout(
            yaxis={"categoryorder": "total ascending"},
            margin=dict(l=10, r=10, t=20, b=10),
        )
        polish_chart(regional_figure, height=430)
        st.plotly_chart(regional_figure, width="stretch")

    with st.expander("Show held-out test metrics table"):
        st.dataframe(test_metrics, width="stretch", hide_index=True)

    st.caption(
        "The test period was evaluated only after the final model was selected using validation performance."
    )


else:
    page_header("Data Quality and Method", "Trace the end-to-end analytical pipeline, verification evidence and methodological limitations.", "Reproducibility & assurance")

    if tests_total:
        verification_label = "PASS" if tests_passed == tests_total else "CHECK REQUIRED"
        st.markdown(
            f"""
            <div class="success-box">
            <b>Technical verification · {verification_label}</b><br>
            <span style="font-size:1.35rem;font-weight:850;">{tests_passed}/{tests_total} formal tests passed</span><br>
            <span class="small-note">Verification covers required files, integrated data structure, chronological splitting, prediction completeness, five-model comparison, forecast coverage, dashboard syntax, user-facing sections and saved-model output.</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Quarter periods", f"{integrated['reference_end'].nunique()}")
    k2.metric("Geographies", f"{integrated['region_name'].nunique()}")
    k3.metric("Integrated rows", f"{len(integrated)}")
    k4.metric("Models compared", f"{len(validation_metrics)}")

    st.subheader("System pipeline")
    st.markdown(
        """
        <div class="pipeline">
          <div class="pipe-step"><div class="pipe-no">Stage 01</div><div class="pipe-title">ONS Data Sources</div></div>
          <div class="pipe-step"><div class="pipe-no">Stage 02</div><div class="pipe-title">Cleaning & Integration</div></div>
          <div class="pipe-step"><div class="pipe-no">Stage 03</div><div class="pipe-title">EDA & Feature Engineering</div></div>
          <div class="pipe-step"><div class="pipe-no">Stage 04</div><div class="pipe-title">Chronological Split & Five Models</div></div>
          <div class="pipe-step"><div class="pipe-no">Stage 05</div><div class="pipe-title">Validation & Held-out Test</div></div>
          <div class="pipe-step"><div class="pipe-no">Stage 06</div><div class="pipe-title">Forecasts & Streamlit Dashboard</div></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    left, right = st.columns(2)

    with left:
        st.subheader("Project datasets")
        st.markdown(
            """
            - **A07:** regional employment, unemployment and inactivity.
            - **EARN05:** regional gross weekly earnings.
            - **VACS02:** United Kingdom manufacturing vacancies.
            - **Population:** annual country and UK aggregate estimates.
            """
        )

        st.subheader("Forecasting method")
        st.markdown(
            """
            - Quarterly master dataset.
            - Next-quarter unemployment rate is the prediction target.
            - Missing calendar quarters are inserted before lag creation.
            - Chronological train, validation and test periods are used.
            - Five models are compared using validation MAE.
            - The selected model is evaluated once on the held-out test set.
            """
        )

    with right:
        st.subheader("Important limitations")
        st.warning(
            """
            1. VACS02 is UK-wide manufacturing data and is not a regional vacancy measure.
            2. Population is unavailable for the nine English regions and is therefore excluded from the core forecasting features.
            3. EARN05 is not seasonally adjusted.
            4. The available quarterly history is limited.
            5. Forecasts are estimates and not guaranteed outcomes.
            6. Current-quarter predictors assume published ONS values are available before forecasting the following quarter.
            """
        )

    with st.expander("Dataset coverage details"):
        coverage = pd.DataFrame(
            {
                "Item": [
                    "Start quarter",
                    "End quarter",
                    "Forecast target",
                    "Quarter periods",
                    "Geographies",
                    "Integrated rows",
                    "Selected model",
                ],
                "Value": [
                    integrated["reference_end"].min().strftime("%Y-%m-%d"),
                    integrated["reference_end"].max().strftime("%Y-%m-%d"),
                    forecast_date.strftime("%Y-%m-%d"),
                    str(integrated["reference_end"].nunique()),
                    str(integrated["region_name"].nunique()),
                    str(len(integrated)),
                    selected_model,
                ],
            }
        )
        coverage["Value"] = coverage["Value"].astype(str)
        st.dataframe(coverage, width="stretch", hide_index=True)

    if not technical_tests.empty:
        with st.expander("Formal technical test results"):
            st.dataframe(technical_tests, width="stretch", hide_index=True)
