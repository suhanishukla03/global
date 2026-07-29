import streamlit as st
import base64

st.set_page_config(
    page_title="Global Budget Dashboard",
    page_icon="🌍",
    layout="wide"
)


def get_base64(image_path):
    with open(image_path, "rb") as img:
        return base64.b64encode(img.read()).decode()

img = get_base64("worldmap.jpg")


st.markdown(f"""
<style>

.stApp {{
    background-color: #F4F7FE;
}}

.block-container {{
    padding-top:0rem;
    padding-left:2rem;
    padding-right:2rem;
    padding-bottom:2rem;
}}

/* HERO */

.hero{{
    background:
        linear-gradient(
            rgba(8,27,58,0.72),
            rgba(8,27,58,0.72)
        ),
        url("data:image/jpg;base64,{img}");

    background-size:cover;
    background-position:center;
    background-repeat:no-repeat;

    border-radius:25px;

    padding:90px 40px;

    text-align:center;

    color:white;

    box-shadow:0px 15px 35px rgba(0,0,0,.18);
}}

.hero h1{{
    font-size:58px;
    font-weight:800;
    margin-bottom:15px;
}}

.hero h3{{
    font-weight:400;
    color:#E5E7EB;
}}

.hero p{{
    font-size:20px;
    color:#D1D5DB;
}}

/* KPI CARDS */

.card{{
    background:white;

    border-radius:18px;

    padding:30px;

    text-align:center;

    box-shadow:0px 8px 18px rgba(0,0,0,.08);

    transition:0.3s;
}}

.card:hover{{
    transform:translateY(-6px);
}}

.number{{
    font-size:40px;
    color:#2563EB;
    font-weight:bold;
}}

.label{{
    font-size:18px;
    color:#555;
}}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">

<h1>🌍 Global Budget Analysis Dashboard</h1>

<h3>Historical Government Budget Allocation (1936–2026)</h3>

<p>
Explore nearly 90 years of government budget allocation across
45 countries using interactive analytics and visualizations.
</p>

</div>
""", unsafe_allow_html=True)

st.write("")
st.write("")


col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class="card">
        <div class="number">45+</div>
        <div class="label">Countries</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
        <div class="number">90</div>
        <div class="label">Years Covered</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="card">
        <div class="number">12+</div>
        <div class="label">Budget Categories</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="card">
        <div class="number">4000+</div>
        <div class="label">Historical Records</div>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.write("")

# -------------------------------------------------
# BUTTON
# -------------------------------------------------

_, center, _ = st.columns([2,1,2])









