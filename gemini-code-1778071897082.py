import streamlit as st
import pandas as pd
import plotly.express as px

# --- PAGE SETUP ---
st.set_page_config(page_title="Lulu Hypermarket Dashboard", layout="wide")

st.title("Lulu Hypermarket Silicon Oasis")
st.subheader("2024 Sales & Customer Dashboard (1,000 transactions across 12 product categories)")

# --- DATA ---
data = {
    "months": ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"],
    "monthly_rev": [10984.91, 9560.83, 14296.05, 13290.5, 11431.81, 10603.07, 13106.43, 11588.74, 11044.52, 16440.79, 15059.3, 17422.78],
    "cats": [["Electronics",40337.57], ["Baby Products",21224.71], ["Meat & Seafood",20207.08], ["Personal Care",17111.55], ["Household",10334.77], ["Grains & Pulses",8898.72], ["Beverages",7901.78], ["Stationery",7006.31], ["Snacks",6917.61], ["Dairy & Eggs",6778.51], ["Bakery",4327.05], ["Fresh Produce",3784.07]],
    "top10": [["AA Batteries 4pk",8117.31], ["USB-C Cable 1m",8071.29], ["Earphones",7364.27], ["LED Bulb 10W",6760.9], ["Ext. Lead 3m",6326.47], ["Chicken Breast",5037.81], ["Baby Wipes 80pk",4950.59], ["Johnson Shampoo",4077.32], ["Body Wash 500ml",4030.9], ["Phone Charger",3697.33]],
    "pay": [["Lulu Gift Card",160], ["Cash",148], ["Apple Pay",142], ["Visa Card",141], ["Samsung Pay",140], ["Mastercard",136], ["Corporate Account",133]],
    "fb": {"Good":219, "Excellent":209, "Very Good":203, "Satisfactory":196, "Poor":173},
    "delivery": {"In-Store":346, "Click & Collect":338, "Home Delivery":316},
    "loyalty": {"Bronze":43626.28, "Platinum":39314.96, "Gold":36508.43, "Silver":35380.06},
    "days": ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"],
    "dow": [24969.12, 26200.06, 23970.66, 20099.62, 18195.34, 18396.62, 22998.31],
    "age": {"18-25":128, "26-35":192, "36-50":299, "51+":381},
    "nat": [["American",102], ["Emirati",96], ["Pakistani",95], ["Sri Lankan",90], ["Chinese",86], ["Filipino",86], ["Indian",82], ["British",80]]
}

# --- KPIs ---
st.markdown("### Key Performance Indicators — 2024")
kpi1, kpi2, kpi3, kpi4, kpi5, kpi6 = st.columns(6)
kpi1.metric("Total Revenue", "AED 154.8K", "1,000 transactions")
kpi2.metric("Avg Basket Value", "AED 154.83", "Per transaction")
kpi3.metric("Units Sold", "5,448", "Across all categories")
kpi4.metric("Avg Customer Rating", "3.67 / 5", "Satisfaction")
kpi5.metric("Complaints Raised", "200", "20% of transactions", delta_color="inverse")
kpi6.metric("Repeat Visits (30d)", "~75%", "Return visit rate")

st.divider()

# --- ROW 1: Monthly Trend ---
st.markdown("#### Monthly Revenue Trend (AED)")
df_months = pd.DataFrame({"Month": data["months"], "Revenue": data["monthly_rev"]})
fig_months = px.bar(df_months, x="Month", y="Revenue", color_discrete_sequence=['#378ADD'])
st.plotly_chart(fig_months, use_container_width=True)

# --- ROW 2: Categories & Top Products ---
col1, col2 = st.columns(2)
with col1:
    st.markdown("#### Revenue by Category")
    df_cats = pd.DataFrame(data["cats"], columns=["Category", "Revenue"]).sort_values(by="Revenue", ascending=True)
    fig_cats = px.bar(df_cats, x="Revenue", y="Category", orientation='h', color="Category", color_discrete_sequence=px.colors.qualitative.Prism)
    st.plotly_chart(fig_cats, use_container_width=True)

with col2:
    st.markdown("#### Top 10 Products (AED)")
    df_prods = pd.DataFrame(data["top10"], columns=["Product", "Revenue"]).sort_values(by="Revenue", ascending=True)
    fig_prods = px.bar(df_prods, x="Revenue", y="Product", orientation='h', color_discrete_sequence=['#3266ad'])
    st.plotly_chart(fig_prods, use_container_width=True)

# --- ROW 3: Payments, Feedback, Delivery ---
col3, col4, col5 = st.columns(3)
with col3:
    st.markdown("#### Payment Methods")
    df_pay = pd.DataFrame(data["pay"], columns=["Method", "Orders"]).sort_values(by="Orders", ascending=True)
    fig_pay = px.bar(df_pay, x="Orders", y="Method", orientation='h', color_discrete_sequence=['#5DCAA5'])
    st.plotly_chart(fig_pay, use_container_width=True)

with col4:
    st.markdown("#### Customer Feedback")
    df_fb = pd.DataFrame(list(data["fb"].items()), columns=["Rating", "Count"])
    fig_fb = px.pie(df_fb, values="Count", names="Rating", hole=0.6, color_discrete_sequence=['#378ADD','#1D9E75','#D85A30','#BA7517','#E24B4A'])
    st.plotly_chart(fig_fb, use_container_width=True)

with col5:
    st.markdown("#### Delivery Mode")
    df_del = pd.DataFrame(list(data["delivery"].items()), columns=["Mode", "Count"])
    fig_del = px.pie(df_del, values="Count", names="Mode", hole=0.6, color_discrete_sequence=['#3266ad','#1D9E75','#D85A30'])
    st.plotly_chart(fig_del, use_container_width=True)

# --- ROW 4: Loyalty & Day of Week ---
col6, col7 = st.columns(2)
with col6:
    st.markdown("#### Revenue by Loyalty Tier (AED)")
    df_loyalty = pd.DataFrame(list(data["loyalty"].items()), columns=["Tier", "Revenue"])
    fig_loyalty = px.bar(df_loyalty, x="Tier", y="Revenue", color="Tier", color_discrete_sequence=['#BA7517','#888780','#EF9F27','#B5D4F4'])
    st.plotly_chart(fig_loyalty, use_container_width=True)

with col7:
    st.markdown("#### Sales by Day of Week (AED)")
    df_dow = pd.DataFrame({"Day": data["days"], "Revenue": data["dow"]})
    fig_dow = px.bar(df_dow, x="Day", y="Revenue", color_discrete_sequence=['#3C3489'])
    st.plotly_chart(fig_dow, use_container_width=True)

# --- ROW 5: Age & Nationality ---
col8, col9 = st.columns(2)
with col8:
    st.markdown("#### Customer Age Groups")
    df_age = pd.DataFrame(list(data["age"].items()), columns=["Age Group", "Count"])
    fig_age = px.pie(df_age, values="Count", names="Age Group", hole=0.6, color_discrete_sequence=['#378ADD','#5DCAA5','#D85A30','#AFA9EC'])
    st.plotly_chart(fig_age, use_container_width=True)

with col9:
    st.markdown("#### Top 8 Nationalities")
    df_nat = pd.DataFrame(data["nat"], columns=["Nationality", "Count"]).sort_values(by="Count", ascending=True)
    fig_nat = px.bar(df_nat, x="Count", y="Nationality", orientation='h', color_discrete_sequence=['#D85A30'])
    st.plotly_chart(fig_nat, use_container_width=True)