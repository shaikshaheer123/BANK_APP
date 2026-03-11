import streamlit as st

# -------------------------
# Page Config
# -------------------------
st.set_page_config(
    page_title="SBI Bank App",
    page_icon="🏦",
    layout="wide"
)

# -------------------------
# Custom CSS
# -------------------------
st.markdown("""
<style>

.main {
    background-color: #f5f7fa;
}

.title {
    text-align:center;
    font-size:40px;
    font-weight:bold;
    color:#0a4fb3;
}

.card {
    padding:20px;
    border-radius:15px;
    background:white;
    box-shadow:0px 4px 10px rgba(0,0,0,0.1);
    margin-bottom:20px;
}

button[kind="primary"] {
    background-color:#0a4fb3;
    border-radius:8px;
}

</style>
""", unsafe_allow_html=True)

# -------------------------
# Bank Class
# -------------------------
class BankApplication:
    bank_name = "SBI"

    def __init__(self, name, account_number, age, mobile_number, balance):
        self.name = name
        self.account_number = account_number
        self.age = age
        self.mobile_number = mobile_number
        self.balance = balance

    def withdraw(self, amount):
        if amount < self.balance:
            self.balance -= amount
            return f"✅ Transaction Successful. Collected ₹{amount}"
        else:
            return "❌ Insufficient Balance"

    def deposit(self, amount):
        self.balance += amount
        return f"💰 Deposit Successful. Total Balance: ₹{self.balance}"

    def update_mobile(self, new_number):
        self.mobile_number = new_number
        return f"📱 Mobile number updated: {self.mobile_number}"

    def check_balance(self):
        return f"💳 Total Account Balance: ₹{self.balance}"


# -------------------------
# Session
# -------------------------
if "account" not in st.session_state:
    st.session_state.account = None

# -------------------------
# Title
# -------------------------
st.markdown('<p class="title">🏦 SBI Smart Banking</p>', unsafe_allow_html=True)

# -------------------------
# Sidebar
# -------------------------
st.sidebar.title("📌 Banking Menu")

menu = st.sidebar.radio(
    "Choose Service",
    [
        "🏦 Create Account",
        "💰 Deposit",
        "💸 Withdraw",
        "📱 Update Mobile",
        "💳 Check Balance"
    ]
)

# -------------------------
# Create Account
# -------------------------
if menu == "🏦 Create Account":

    st.markdown("### Create New Bank Account")

    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("Full Name")
        age = st.number_input("Age", min_value=18)

    with col2:
        account_number = st.text_input("Account Number")
        mobile = st.text_input("Mobile Number")

    balance = st.number_input("Initial Deposit", min_value=0)

    if st.button("Create Account"):
        st.session_state.account = BankApplication(
            name, account_number, age, mobile, balance
        )
        st.success("🎉 Account Created Successfully!")

# -------------------------
# Deposit
# -------------------------
elif menu == "💰 Deposit":

    st.markdown("### Deposit Money")

    if st.session_state.account:

        amount = st.number_input("Enter Amount")

        if st.button("Deposit Money"):
            result = st.session_state.account.deposit(amount)
            st.success(result)

    else:
        st.warning("⚠️ Please create an account first.")

# -------------------------
# Withdraw
# -------------------------
elif menu == "💸 Withdraw":

    st.markdown("### Withdraw Money")

    if st.session_state.account:

        amount = st.number_input("Enter Amount")

        if st.button("Withdraw Money"):
            result = st.session_state.account.withdraw(amount)
            st.success(result)

    else:
        st.warning("⚠️ Please create an account first.")

# -------------------------
# Update Mobile
# -------------------------
elif menu == "📱 Update Mobile":

    st.markdown("### Update Mobile Number")

    if st.session_state.account:

        new_mobile = st.text_input("Enter New Mobile Number")

        if st.button("Update Number"):
            result = st.session_state.account.update_mobile(new_mobile)
            st.success(result)

    else:
        st.warning("⚠️ Please create an account first.")

# -------------------------
# Check Balance
# -------------------------
elif menu == "💳 Check Balance":

    st.markdown("### Account Balance")

    if st.session_state.account:

        balance = st.session_state.account.check_balance()

        st.info(balance)

    else:
        st.warning("⚠️ Please create an account first.")