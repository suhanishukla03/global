import streamlit as st
st.set_page_config(
    page_title="About",
    page_icon="🌍",
    layout="wide"
)
st.markdown("""
<style>
.stApp{
    background:#F4F7FE;
}
.block-container{
    padding-top:1rem;
    padding-left:2rem;
    padding-right:2rem;
    padding-bottom:2rem;
}
.title{
    text-align:center;
    color:#0F172A;
    font-size:42px;
    font-weight:bold;
    margin-bottom:10px;
}
.subtitle{
    text-align:center;
    color:#64748B;
    font-size:18px;
    margin-bottom:40px;
}
.card{
background:white;
padding:28px;
border-radius:18px;
box-shadow:0px 8px 20px rgba(0,0,0,.08);
}
.card h2{
color:Black;!important;
margin-bottom:15px;
}
.card p{
color:#475569;
font-size:17px;
line-height:1.8;
}
img{
border-radius:18px;
}
</style>
""", unsafe_allow_html=True)
st.markdown('<div class="title">About the Dataset</div>',
unsafe_allow_html=True)

st.markdown("""
<div class="subtitle">

Understanding historical government budget allocation
through interactive visualizations.

</div>
""", unsafe_allow_html=True)



left,right=st.columns([2,1])

with left:

    st.markdown("""

<div class="card">

<h2>🌍 Overview</h2>

<p>

The dataset provides a historical view of global budgets across countries and categories. It highlights how spending patterns vary by year and sector, allowing comparisons of distribution and growth trends. Overall, it enables clear insights into budget allocation, country‑wise differences, and long‑term financial trajectories.

</p>

</div>

""",unsafe_allow_html=True)

with right:

    st.image(
        "bbr.jpg",
        use_container_width=True
    )

st.write("")


left,right=st.columns([1,2])

with left:

    st.image(
        "bbd.jpg.jpg",
        use_container_width=True
    )

with right:

    st.markdown("""

<div class="card">

<h2>📊 Dataset Information</h2>

<p>

Country → Names of countries included in the dataset.

Year → Historical timeline of budget allocations.

Budget Categories → Multiple numeric columns such as Defense, Education, Healthcare, Infrastructure, etc.

Budget Values → Actual spending figures for each category, by country and year.

Total/Overall Budget (if present) → Aggregate spending across all categories.
</p>

</div>

""",unsafe_allow_html=True)

st.write("")



left,right=st.columns([2,1])

with left:

    st.markdown("""

<div class="card">

<h2>💰 Budget Categories</h2>

<p>
Defense / Military Spending

Healthcare / Medical Services

Education / Schools & Universities

Infrastructure / Development Projects

Social Welfare / Public Programs

Technology & Innovation

Environmental / Sustainability Initiatives

Total Budget (aggregate across categories)



</p>

</div>

""",unsafe_allow_html=True)

with right:

    st.image(
        "budge.jpg",
        use_container_width=True
    )

st.write("")
left, right = st.columns([1,2])

with left:

    st.image(
        "hhd.jpg",
        use_container_width=True
    )

with right:

    st.markdown("""

<div class="card">

<h2>📈 Historical Trends</h2>

<p>
The historical trends in your dataset show steady growth in education and infrastructure budgets, sharp increases in healthcare spending especially around 2020–21, and fluctuating defense allocations tied to global events. Government debt and interest expenses have risen over time, reflecting fiscal pressures, while social welfare spending has expanded consistently due to aging populations and policy commitments.

</p>

</div>

""", unsafe_allow_html=True)

st.write("")
left, right = st.columns([2,1])

with left:

    st.markdown("""

<div class="card">

<h2>🔍 Key Insights</h2>

<p>

Defense and healthcare budgets show the sharpest growth, with healthcare peaking during the COVID‑19 years.

Education and infrastructure spending remain steady, reflecting long‑term development priorities.

Government debt and interest expenses have risen, highlighting fiscal pressures across countries.

</p>

</div>

""", unsafe_allow_html=True)

with right:

    st.image(
        "fps.jpg",
        use_container_width=True
    )

st.write("")


left, right = st.columns([1,2])

with left:

    st.image(
        "ffp.jpg",
        use_container_width=True
    )

with right:

    st.markdown("""

<div class="card">

<h2>📌 Conclusion</h2>

<p>

Global budgets reveal a clear shift toward social welfare and healthcare, while defense remains event‑driven. The overall trend points to rising fiscal commitments and debt, underscoring the need for sustainable financial strategies.

</p>

</div>

""", unsafe_allow_html=True)

st.write("")

