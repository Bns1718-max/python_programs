import streamlit as st

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="Personal Expenses & Savings Estimator",
    page_icon="💰",

)

# --- HEADERS & TITLE HIERARCHY ---
st.title("💰 Personal Expenses & Savings Estimator")
st.header("Financial Budgeting & Goal Tracker")
st.subheader("Manage monthly cash flows, track expenses, and evaluate your savings targets.")

# --- CAPTION EXPLANATION ---
st.caption("ℹ️ Note: This tool is designed for budgeting practice, expense monitoring, and personal finance estimation.")

st.divider()

# --- INCOME & SAVINGS TARGET CONFIGURATION ---
st.markdown("### ⚙️ Income & Savings Goals")
col_inc1, col_inc2 = st.columns(2)
with col_inc1:
    monthly_income = st.number_input("Monthly Income (₹)", min_value=1000.0, max_value=1000000.0, value=60000.0, step=1000.0)
with col_inc2:
    target_savings_pct = st.slider("Target Savings Goal (%)", min_value=0, max_value=100, value=25, step=5)

st.divider()

# --- EXPENSE SLIDERS ---
st.markdown("### 📊 Monthly Expense Sliders")
st.caption("Adjust the sliders below to allocate your monthly spending across categories:")

col_exp1, col_exp2 = st.columns(2)
with col_exp1:
    rent = st.slider("Housing / Rent (₹)", 0, int(monthly_income), 15000, 500)
    food = st.slider("Food & Groceries (₹)", 0, int(monthly_income), 8000, 500)
    utilities = st.slider("Utilities & Bills (₹)", 0, int(monthly_income), 3000, 100)
with col_exp2:
    transport = st.slider("Transportation / Fuel (₹)", 0, int(monthly_income), 5000, 100)
    misc = st.slider("Miscellaneous / Leisure (₹)", 0, int(monthly_income), 4000, 100)

# --- CALCULATIONS ---
total_expenses = rent + food + utilities + transport + misc
target_savings_amount = monthly_income * (target_savings_pct / 100.0)
actual_savings = monthly_income - total_expenses
remaining_balance = actual_savings # cash left after expenses

st.divider()

# --- RESULTS & TARGET ASSESSMENT ---
st.header("📈 Financial Summary & Goal Assessment")

res_col1, res_col2 = st.columns([1, 2])


with res_col2:
    st.metric(label="Total Monthly Expenses", value=f"₹{total_expenses:,.2f}")
    st.metric(label="Actual Savings (Income - Expenses)", value=f"₹{actual_savings:,.2f}")
    st.metric(label="Target Savings Required ({target_savings_pct}%)", value=f"₹{target_savings_amount:,.2f}")
    
    # Check whether the savings target has been achieved
    if actual_savings >= target_savings_amount:
        surplus = actual_savings - target_savings_amount
        st.success(f"🎯 **Target Achieved!** Great job! You saved ₹{surplus:,.2f} *above* your target savings goal.")
    else:
        deficit = target_savings_amount - actual_savings
        st.error(f"⚠️ **Target Missed!** You are short by ₹{deficit:,.2f} to meet your {target_savings_pct}% savings goal. Try reducing expenses.")