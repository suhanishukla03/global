import streamlit as st
import pandas as pd
import plotly.express as px
import base64



st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide"
)



df = pd.read_csv("Master_Global_Budgets_Historical.csv")


def get_base64(image_path):
    with open(image_path, "rb") as img:
        return base64.b64encode(img.read()).decode()

img = get_base64("global.jpg")


st.markdown(f"""
<style>

.stApp {{
    background:#F4F7FE;
}}

.block-container{{
    padding-top:0rem;
    padding-left:2rem;
    padding-right:2rem;
}}

.hero{{
    background:
    linear-gradient(rgba(7,25,60,.72),
    rgba(7,25,60,.72)),
    url("data:image/jpg;base64,{img}");

    background-size:cover;
    background-position:center;

    border-radius:25px;

    padding:70px;

    color:white;

    text-align:center;

    margin-bottom:25px;
}}

.hero h1{{
    font-size:52px;
    font-weight:800;
}}

.hero p{{
    font-size:20px;
    color:#E2E8F0;
}}

.filter-box{{
    background:white;
    padding:20px;
    border-radius:18px;
    box-shadow:0 8px 20px rgba(0,0,0,.08);
    margin-bottom:25px;
}}

.card{{
    background:white;
    padding:25px;
    border-radius:18px;
    text-align:center;
    box-shadow:0 8px 20px rgba(0,0,0,.08);
}}

.metric{{
    font-size:34px;
    font-weight:bold;
    color:#2563EB;
}}

.label{{
    color:#334155;
    font-size:17px;
}}

</style>
""", unsafe_allow_html=True)


st.markdown("""

<div class="hero">

<h1>🌍 Global Budget Analysis Dashboard</h1>

<p>

Analyze historical government budget allocation
across countries using interactive visualizations.

</p>

</div>

""", unsafe_allow_html=True)

# ---------------------------------------------------------
# FILTERS
# ---------------------------------------------------------

st.markdown(
    "<h2 style=color:Black;'>🔍 Filter Data Set</h2>",
    unsafe_allow_html=True
)

c1, c2, c3 = st.columns(3)

with c1:
    country = st.selectbox(
        "Country",
        ["All"] + sorted(df["Country"].unique().tolist())
    )

with c2:
    year = st.selectbox(
        "Year",
        ["All"] + sorted(df["Year"].unique().tolist())
    )

with c3:
    budget_min, budget_max = st.slider(
        "Budget Range (Billions USD)",
        float(df["Total_Budget_Billions_USD"].min()),
        float(df["Total_Budget_Billions_USD"].max()),
        (
            float(df["Total_Budget_Billions_USD"].min()),
            float(df["Total_Budget_Billions_USD"].max())
        )
    )

filtered = df.copy()

if country != "All":
    filtered = filtered[
        filtered["Country"] == country
    ]

if year != "All":
    filtered = filtered[
        filtered["Year"] == year
    ]

filtered = filtered[
    (filtered["Total_Budget_Billions_USD"] >= budget_min) &
    (filtered["Total_Budget_Billions_USD"] <= budget_max)
]


k1,k2,k3,k4 = st.columns(4)

with k1:

    st.markdown(f"""

<div class="card">

<div class="metric">

${filtered['Total_Budget_Billions_USD'].sum():,.0f}B

</div>

<div class="label">

Total Budget

</div>

</div>

""", unsafe_allow_html=True)

with k2:

    st.markdown(f"""

<div class="card">

<div class="metric">

{filtered['Country'].nunique()}

</div>

<div class="label">

Countries

</div>

</div>

""", unsafe_allow_html=True)

with k3:

    st.markdown(f"""

<div class="card">

<div class="metric">

{filtered['Year'].nunique()}

</div>

<div class="label">

Years

</div>

</div>

""", unsafe_allow_html=True)

with k4:

    st.markdown(f"""

<div class="card">

<div class="metric">

{len(filtered)}

</div>

<div class="label">

Records

</div>

</div>

""", unsafe_allow_html=True)

st.write("")
st.write("")
st.markdown(
    "<h2 style=color:Black;'>📋 Global Budget Dataset</h2>",
    unsafe_allow_html=True
)

st.markdown(
    "Browse, search and download the filtered dataset."
)

search = st.text_input(
    "🔍 Search Country",
    placeholder="Type country name..."
)

table_df = filtered.copy()

if search:
    table_df = table_df[
        table_df["Country"]
        .str.contains(search, case=False)
    ]

st.dataframe(
    table_df,
    use_container_width=True,
    hide_index=True,
    height=450
)

st.write("")



csv = table_df.to_csv(index=False).encode("utf-8")



st.write("")
st.divider()
st.write("")


st.markdown(
    "<h2 style='color:black;'>📈 Budget Visulization</h2>",
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)



with col1:

    top_country = (
        filtered.groupby("Country")["Total_Budget_Billions_USD"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig1 = px.bar(
        top_country,
        x="Total_Budget_Billions_USD",
        y="Country",
        orientation="h",
        title="Top 10 Countries by Total Budget",
        text_auto=".2f",
        color="Total_Budget_Billions_USD",
        color_continuous_scale="Blues"
    )

    fig1.update_layout(
        template="plotly_white",
        height=500,
        title_x=0.2,
        coloraxis_showscale=False,
        margin=dict(l=20,r=20,t=60,b=20)
    )

    st.plotly_chart(fig1, use_container_width=True)


with col2:

    budget = {
        "Education":
        filtered["Education_Amount_Billions_USD"].sum(),

        "Health":
        filtered["Health_Amount_Billions_USD"].sum(),

        "Defense":
        filtered["Defense_Amount_Billions_USD"].sum(),

        "Infrastructure":
        filtered["Infrastructure_Amount_Billions_USD"].sum(),

        "Agriculture":
        filtered["Agriculture_Amount_Billions_USD"].sum(),

        "Social Welfare":
        filtered["Social_Welfare_Amount_Billions_USD"].sum(),

        "Administration":
        filtered["Administration_and_Others_Amount_Billions_USD"].sum()
    }

    pie = pd.DataFrame({
        "Category": budget.keys(),
        "Budget": budget.values()
    })

    fig2 = px.pie(
        pie,
        names="Category",
        values="Budget",
        hole=0.55,
        title="Budget Allocation by Category"
    )

    fig2.update_traces(
        textposition="inside",
        textinfo="percent+label"
    )

    fig2.update_layout(
        template="plotly_white",
        height=500,
        title_x=0.2
    )

    st.plotly_chart(fig2, use_container_width=True)


st.write("")
st.markdown(
    "<h2 style='color:Black;'>📊 Budget Trend & Analysis</h2>",
    unsafe_allow_html=True
)

col3, col4 = st.columns(2)



with col3:

    yearly_budget = (
        filtered.groupby("Year")["Total_Budget_Billions_USD"]
        .sum()
        .reset_index()
    )

    fig3 = px.line(
        yearly_budget,
        x="Year",
        y="Total_Budget_Billions_USD",
        title="Historical Budget Trend",
        markers=True
    )

    fig3.update_layout(
        template="plotly_white",
        height=500,
        title_x=0.25,
        xaxis_title="Year",
        yaxis_title="Total Budget (Billions USD)"
    )

    fig3.update_traces(
        line=dict(width=4),
        marker=dict(size=8)
    )

    st.plotly_chart(fig3, use_container_width=True)



with col4:

    fig4 = px.scatter(
        filtered,
        x="Year",
        y="Total_Budget_Billions_USD",
        color="Country",
        size="Total_Budget_Billions_USD",
        hover_name="Country",
        title="Budget Distribution by Year"
    )

    fig4.update_layout(
        template="plotly_white",
        height=500,
        title_x=0.25,
        xaxis_title="Year",
        yaxis_title="Total Budget (Billions USD)"
    )

    st.plotly_chart(fig4, use_container_width=True)

st.write("")

st.markdown(
    "<h2 style='color:Black;'>🌍 Advanced Budget Analysics</h2>",
    unsafe_allow_html=True
)

col5, col6 = st.columns(2)



with col5:

    pie = (
        filtered.groupby("Country")["Total_Budget_Billions_USD"]
        .sum()
        .reset_index()
        .sort_values(by="Total_Budget_Billions_USD", ascending=False)
        .head(10)
    )

    fig5 = px.pie(
        pie,
        names="Country",
        values="Total_Budget_Billions_USD",
        title="Top 10 Countries by Total Budget",
        hole=0.45
    )

    fig5.update_traces(
        textinfo="percent+label",
        textfont_size=14
    )

    fig5.update_layout(
        height=550,
        showlegend=True,
        legend_title="Country",
        title_x=0.25
    )

    st.plotly_chart(fig5, use_container_width=True)

    st.markdown("""
**Observation:**
- This chart shows the **Top 10 countries** contributing the highest total government budgets.
- Larger slices represent countries with larger cumulative budgets.
""")

with col6:

    top_budget = (
        filtered.groupby("Country")["Total_Budget_Billions_USD"]
        .sum()
        .reset_index()
        .sort_values(
            by="Total_Budget_Billions_USD",
            ascending=False
        )
        .head(10)
    )

    fig6 = px.bar(
        top_budget,
        x="Country",
        y="Total_Budget_Billions_USD",
        color="Total_Budget_Billions_USD",
        color_continuous_scale="Viridis",
        title="Top 10 Countries by Total Budget"
    )

    fig6.update_layout(
        template="plotly_white",
        height=550,
        title_x=0.25,
        xaxis_title="Country",
        yaxis_title="Budget (Billions USD)"
    )

    st.plotly_chart(fig6, use_container_width=True)

    st.markdown("""
**Observation**

- Top 10 countries are displayed.
- Taller bars indicate larger government budgets.
- This chart makes comparison between countries easy.
""")


