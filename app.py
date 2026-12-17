import streamlit as st

st.set_page_config(page_title="Net Payout Calculator & Tool Hub", page_icon="🧮", layout="centered")

st.title("Net Payout Calculator & Tool Hub")
st.caption("Calculate estimated net proceeds after fees/spreads, then browse recommended tools.")

# --- 1. Calculator Section ---
st.subheader("1. Net Payout & Fee Calculator")

col1, col2, col3 = st.columns(3)
with col1:
    gross = st.number_input("Gross Amount", min_value=0.0, value=1000.0, step=10.0)
with col2:
    fee_pct = st.number_input("Fee / Spread (%)", min_value=0.0, value=1.5, step=0.1)
with col3:
    fixed_fee = st.number_input("Fixed Fee", min_value=0.0, value=2.0, step=0.5)

pct_fee = gross * (fee_pct / 100.0)
total_fee = pct_fee + fixed_fee
net_payout = max(0.0, gross - total_fee)
effective_pct = (total_fee / gross * 100.0) if gross > 0 else 0.0

m1, m2, m3 = st.columns(3)
m1.metric("Estimated Net Payout", f"{net_payout:,.2f}")
m2.metric("Total Fees", f"{total_fee:,.2f}")
m3.metric("Effective Fee %", f"{effective_pct:.2f}%")

summary_text = (
    f"Gross: {gross:,.2f} | Net Payout: {net_payout:,.2f} | "
    f"Total Fees: {total_fee:,.2f} ({effective_pct:.2f}%)"
)

st.info(summary_text)

st.divider()

# --- 2. Affiliate / Tool Hub Section ---
st.subheader("2. Recommended Tools & Platforms")

tools = [
    {
        "name": "Bybit",
        "category": "Payments & Transfers",
        "note": "Low-fee crypto and derivatives exchange with clear fee visibility.",
        "url": "https://www.bybit.com/invite?ref=XVWP7VP&medium=referral&utm_campaign=evergreen",
        "cta": "Open Bybit",
    },
    {
        "name": "Bybit (Secondary / Spreads)",
        "category": "Payments & Transfers",
        "note": "Useful for checking maker/taker fees and execution spreads on trades.",
        "url": "https://www.bybit.com/invite?ref=XVWP7VP&medium=referral&utm_campaign=evergreen",
        "cta": "Open Bybit",
    },
    {
        "name": "TradingView",
        "category": "Workflow & Tracking",
        "note": "Charts, alerts, and trade tracking to plan setups and review entries.",
        "url": "https://www.tradingview.com/pricing/?share_your_love=kelvin1001tanui",
        "cta": "Open TradingView",
    },
]

categories = ["All", "Payments & Transfers", "Workflow & Tracking"]
selected_cat = st.selectbox("Filter by category", categories)

filtered_tools = (
    tools if selected_cat == "All" else [t for t in tools if t["category"] == selected_cat]
)

for tool in filtered_tools:
    with st.container(border=True):
        st.markdown(f"**{tool['name']}** — *{tool['category']}*")
        st.write(tool["note"])
        st.link_button(tool["cta"], tool["url"])

st.caption(
    "Disclosure: Some links above may be referral or affiliate links, which can earn a commission at no extra cost to you."
)
