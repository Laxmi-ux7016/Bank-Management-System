import streamlit as st

# Page Config
st.set_page_config(
    page_title="NovaTrust Bank",
    page_icon="🏦",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>

.stApp {
    background: linear-gradient(to right, #0f172a, #1e3a8a);
}

.header {
    background: linear-gradient(90deg, #2563eb, #06b6d4);
    padding: 25px;
    border-radius: 20px;
    text-align: center;
    color: white;
    box-shadow: 0px 5px 20px rgba(0,0,0,0.3);
}

.card {
    background-color: rgba(255,255,255,0.08);
    backdrop-filter: blur(15px);
    padding: 30px;
    border-radius: 20px;
    color: white;
    box-shadow: 0px 8px 20px rgba(0,0,0,0.2);
}

.stButton>button {
    width: 100%;
    height: 50px;
    border-radius: 12px;
    background: #06b6d4;
    color: white;
    font-size: 18px;
    border: none;
}

.stButton>button:hover {
    background: #0891b2;
}

section[data-testid="stSidebar"] {
    background-color: #111827;
}

</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="header">
<h1>🏦 NovaTrust Bank</h1>
<h4>Secure • Smart • Trusted Banking</h4>
</div>
""", unsafe_allow_html=True)

st.write("")

# Sidebar
menu = st.sidebar.radio(
    "📋 Menu",
    [
        "🏠 Dashboard",
        "➕ Create Account",
        "💰 Deposit Money",
        "💸 Withdraw Money",
        "👤 Account Details",
        "✏ Update Details",
        "🗑 Delete Account"
    ]
)

# Dashboard
if menu == "🏠 Dashboard":

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="card">
        <h2>👥 Total Customers</h2>
        <h1>1250</h1>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
        <h2>💰 Total Balance</h2>
        <h1>₹12,50,000</h1>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="card">
        <h2>🏦 Active Accounts</h2>
        <h1>1135</h1>
        </div>
        """, unsafe_allow_html=True)

# Create Account
elif menu == "➕ Create Account":

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.subheader("Create New Account")

    name = st.text_input("Full Name")
    age = st.number_input("Age", min_value=12)
    email = st.text_input("Email")
    pin = st.text_input("4-Digit PIN", type="password")

    if st.button("Create Account"):
        st.success("✅ Account Created Successfully!")

    st.markdown('</div>', unsafe_allow_html=True)

# Deposit
elif menu == "💰 Deposit Money":

    st.markdown('<div class="card">', unsafe_allow_html=True)

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=0)

    if st.button("Deposit"):
        st.success("₹ Amount Deposited Successfully")

    st.markdown('</div>', unsafe_allow_html=True)

# Withdraw
elif menu == "💸 Withdraw Money":

    st.markdown('<div class="card">', unsafe_allow_html=True)

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=0)

    if st.button("Withdraw"):
        st.success("Withdrawal Successful")

    st.markdown('</div>', unsafe_allow_html=True)

# Account Details
elif menu == "👤 Account Details":

    st.markdown('<div class="card">', unsafe_allow_html=True)

    acc = st.text_input("Account Number")  
    pin = st.text_input("PIN", type="password")

    if st.button("Show Details"):
        st.info("Customer details will appear here.")

    st.markdown('</div>', unsafe_allow_html=True)

# Update
elif menu == "✏ Update Details":

    st.markdown('<div class="card">', unsafe_allow_html=True)

    name = st.text_input("New Name")
    email = st.text_input("New Email")
    pin = st.text_input("New PIN", type="password")

    if st.button("Update"):
        st.success("Details Updated Successfully")

    st.markdown('</div>', unsafe_allow_html=True)

# Delete
elif menu == "🗑 Delete Account":

    st.markdown('<div class="card">', unsafe_allow_html=True)

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Delete Account"):
        st.error("Account Deleted Successfully")

    st.markdown('</div>', unsafe_allow_html=True)