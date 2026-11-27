
import streamlit as st
import pandas as pd

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Sales Analytics Pro",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM DESIGN ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f172a, #172554);
    color: white;
}
[data-testid="stSidebar"] {
    background: #111827;
}
h1, h2, h3, p, label {
    color: white !important;
}
.metric-card {
    background: linear-gradient(135deg, #1e3a8a, #312e81);
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #475569;
    box-shadow: 0 4px 15px rgba(0,0,0,0.2);
}
.metric-title {
    color: #cbd5e1;
    font-size: 15px;
}
.metric-value {
    color: white;
    font-size: 29px;
    font-weight: bold;
}
.metric-change {
    color: #4ade80;
    font-size: 14px;
}
.section {
    background: #1e293b;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #334155;
    margin-bottom: 15px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SAMPLE DATA ----------------
data = pd.DataFrame({
    "Month": ["Jan", "Feb", "Mar", "Apr", "May",
              "Jun", "Jul", "Aug", "Sep", "Oct",
              "Nov", "Dec"],
    "Sales": [25000, 32000, 28000, 40000, 45000,
              38000, 52000, 48000, 55000, 60000,
              58000, 72000],
    "Orders": [120, 145, 135, 180, 195, 170,
               220, 210, 240, 260, 250, 310],
    "Customers": [90, 110, 100, 145, 155, 140,
                  175, 165, 190, 205, 200, 250],
    "Profit": [5000, 7000, 6000, 9000, 11000,
               8500, 13000, 12000, 14000, 16000,
               15000, 20000]
})

# ---------------- SIDEBAR ----------------
st.sidebar.title("📊 SALES PRO")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "NAVIGATION",
    ["Dashboard", "Sales Report", "About"]
)

st.sidebar.markdown("---")
st.sidebar.subheader("Dashboard Filters")

selected_months = st.sidebar.multiselect(
    "Select Months",
    data["Month"].tolist(),
    default=data["Month"].tolist()
)

# ---------------- FILTER DATA ----------------
filtered_data = data[
    data["Month"].isin(selected_months)
]

# ---------------- HEADER ----------------
st.title("📊 Sales Analytics Dashboard")
st.write("Welcome to your business performance overview.")

st.markdown("---")

# ---------------- DASHBOARD PAGE ----------------
if page == "Dashboard":

    if filtered_data.empty:
        st.warning("Please select at least one month.")
        st.stop()

    total_sales = filtered_data["Sales"].sum()
    total_orders = filtered_data["Orders"].sum()
    total_customers = filtered_data["Customers"].sum()
    total_profit = filtered_data["Profit"].sum()

    # KPI CARDS
    st.subheader("📌 Business Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">💰 Total Sales</div>
            <div class="metric-value">₹{total_sales:,.0f}</div>
            <div class="metric-change">↑ Revenue</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">📦 Total Orders</div>
            <div class="metric-value">{total_orders:,}</div>
            <div class="metric-change">↑ Orders</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">👥 Customers</div>
            <div class="metric-value">{total_customers:,}</div>
            <div class="metric-change">↑ Customers</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">📈 Total Profit</div>
            <div class="metric-value">₹{total_profit:,.0f}</div>
            <div class="metric-change">↑ Profit</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # SALES CHART
    st.subheader("📈 Monthly Sales Trend")

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.markdown('<div class="section">', unsafe_allow_html=True)
        st.write("**Sales Performance**")
        st.area_chart(
            filtered_data.set_index("Month")[["Sales"]],
            color="#38bdf8"
        )
        st.markdown('</div>', unsafe_allow_html=True)

    with chart_col2:
        st.markdown('<div class="section">', unsafe_allow_html=True)
        st.write("**Monthly Orders**")
        st.bar_chart(
            filtered_data.set_index("Month")[["Orders"]],
            color="#a78bfa"
        )
        st.markdown('</div>', unsafe_allow_html=True)

    # PROFIT CHART
    st.subheader("💹 Profit Analysis")
    st.line_chart(
        filtered_data.set_index("Month")[["Profit"]],
        color="#4ade80"
    )

    # DATA TABLE
    st.subheader("📋 Detailed Sales Report")
    st.dataframe(
        filtered_data,
        use_container_width=True,
        hide_index=True
    )

    # DOWNLOAD BUTTON
    csv = filtered_data.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇️ Download Sales Report",
        data=csv,
        file_name="sales_report.csv",
        mime="text/csv"
    )

# ---------------- SALES REPORT PAGE ----------------
elif page == "Sales Report":

    st.subheader("📋 Complete Sales Report")

    if filtered_data.empty:
        st.warning("Please select at least one month.")
    else:
        st.dataframe(
            filtered_data,
            use_container_width=True,
            hide_index=True
        )

        st.write("### Sales Summary")
        st.write(
            f"Total Revenue: ₹{filtered_data['Sales'].sum():,.0f}"
        )
        st.write(
            f"Total Orders: {filtered_data['Orders'].sum():,}"
        )
        st.write(
            f"Total Profit: ₹{filtered_data['Profit'].sum():,.0f}"
        )

# ---------------- ABOUT PAGE ----------------
elif page == "About":

    st.subheader("About This Dashboard")

    st.write("""
    Welcome to Sales Analytics Pro!

    This dashboard helps businesses monitor:

    - Total sales and revenue
    - Customer performance
    - Order statistics
    - Monthly sales trends
    - Business profitability
    - Downloadable sales reports

    **Technology Used:**
    - Python
    - Streamlit
    - Pandas
    """)

    st.success("Thank you for using Sales Analytics Pro!")

# ---------------- FOOTER ----------------
st.markdown("---")
st.caption("© 2026 Sales Analytics Pro | Built with Python and Streamlit 🚀")
