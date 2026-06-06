import json
import random
import string
import hashlib
from pathlib import Path

import streamlit as st

# ─── Page Config ────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="VAULT · Banking",
    page_icon="🏦",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ─── Styling ──────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=JetBrains+Mono:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'JetBrains Mono', monospace;
    background-color: #0a0a0f;
    color: #e8e6df;
}
.stApp { background: #0a0a0f; }
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 2.5rem 2rem 4rem; max-width: 720px; }

/* ── Header ── */
.vault-header {
    text-align: center;
    padding: 2.5rem 0 1.5rem;
    border-bottom: 1px solid #1e1e2e;
    margin-bottom: 2rem;
}
.vault-header h1 {
    font-family: 'Syne', sans-serif;
    font-size: 3rem;
    font-weight: 800;
    letter-spacing: -0.04em;
    color: #c8f135;
    margin: 0;
    line-height: 1;
}
.vault-header p {
    font-size: 0.7rem;
    letter-spacing: 0.25em;
    color: #5a5a6e;
    margin-top: 0.4rem;
    text-transform: uppercase;
}

/* ── Cards ── */
.card {
    background: #111118;
    border: 1px solid #1e1e2e;
    border-radius: 2px;
    padding: 1.5rem;
    margin-bottom: 1rem;
}
.card-accent { border-left: 3px solid #c8f135; }
.card-danger  { border-left: 3px solid #ff4444; border-color: #3a1a1a; }

/* ── Labels ── */
.section-label {
    font-size: 0.65rem;
    letter-spacing: 0.3em;
    text-transform: uppercase;
    color: #c8f135;
    margin-bottom: 1rem;
    display: block;
}

/* ── Balance ── */
.balance-display {
    font-family: 'Syne', sans-serif;
    font-size: 2.8rem;
    font-weight: 700;
    color: #c8f135;
    letter-spacing: -0.03em;
    line-height: 1;
}
.balance-label {
    font-size: 0.65rem;
    letter-spacing: 0.2em;
    color: #5a5a6e;
    text-transform: uppercase;
    margin-bottom: 0.3rem;
}

/* ── Account pill ── */
.acc-pill {
    display: inline-block;
    background: #1a1a2a;
    border: 1px solid #2a2a3e;
    border-radius: 2px;
    padding: 0.5rem 1rem;
    font-size: 1.1rem;
    letter-spacing: 0.2em;
    color: #c8f135;
    margin-top: 0.5rem;
}

/* ── Inputs ── */
div[data-testid="stTextInput"] input,
div[data-testid="stNumberInput"] input {
    background: #0e0e18 !important;
    border: 1px solid #2a2a3e !important;
    border-radius: 2px !important;
    color: #e8e6df !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.85rem !important;
}
div[data-testid="stTextInput"] input:focus,
div[data-testid="stNumberInput"] input:focus {
    border-color: #c8f135 !important;
    box-shadow: 0 0 0 1px #c8f135 !important;
}
label, .stTextInput label, .stNumberInput label {
    font-size: 0.65rem !important;
    letter-spacing: 0.2em !important;
    text-transform: uppercase !important;
    color: #5a5a6e !important;
    font-family: 'JetBrains Mono', monospace !important;
}

/* ── Buttons ── */
div.stButton > button {
    background: #c8f135 !important;
    color: #0a0a0f !important;
    border: none !important;
    border-radius: 2px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.8rem !important;
    letter-spacing: 0.15em !important;
    text-transform: uppercase !important;
    padding: 0.6rem 1.5rem !important;
    width: 100% !important;
    transition: all 0.15s ease !important;
}
div.stButton > button:hover {
    background: #deff4f !important;
    box-shadow: 0 4px 20px rgba(200,241,53,0.25) !important;
    transform: translateY(-1px) !important;
}

/* ── Alerts ── */
div[data-testid="stAlert"] {
    border-radius: 2px !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.8rem !important;
}

/* ── Tabs ── */
div[data-testid="stTabs"] button {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.68rem !important;
    letter-spacing: 0.12em !important;
    text-transform: uppercase !important;
    color: #5a5a6e !important;
}
div[data-testid="stTabs"] button[aria-selected="true"] {
    color: #c8f135 !important;
    border-bottom-color: #c8f135 !important;
}

/* ── Detail rows ── */
.detail-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0.65rem 0;
    border-bottom: 1px solid #1a1a24;
    font-size: 0.82rem;
}
.detail-row:last-child { border-bottom: none; }
.detail-key {
    color: #5a5a6e;
    font-size: 0.63rem;
    letter-spacing: 0.15em;
    text-transform: uppercase;
}
.detail-val { color: #e8e6df; }

/* ── Checkbox ── */
div[data-testid="stCheckbox"] label {
    font-size: 0.75rem !important;
    letter-spacing: 0.05em !important;
    text-transform: none !important;
    color: #9090a8 !important;
}
</style>
""", unsafe_allow_html=True)

# ─── Database helpers ─────────────────────────────────────────────────────────
DB_FILE = "vault_database.json"

def load_data():
    if Path(DB_FILE).exists():
        with open(DB_FILE) as f:
            return json.load(f)
    return []

def save_data(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=2)

def generate_account_no():
    alpha = random.choices(string.ascii_uppercase, k=4)
    num   = random.choices(string.digits, k=8)
    acc   = alpha + num
    random.shuffle(acc)
    return "".join(acc)

def hash_pin(pin: int) -> str:
    return hashlib.sha256(str(pin).encode()).hexdigest()

def verify_pin(raw_pin: int, hashed: str) -> bool:
    return hash_pin(raw_pin) == hashed

def find_user(data, accno, pin):
    for user in data:
        if user["Account no."] == accno and verify_pin(pin, user["pin_hash"]):
            return user
    return None

# ─── Session state ────────────────────────────────────────────────────────────
if "data" not in st.session_state:
    st.session_state.data = load_data()

data = st.session_state.data

# ─── Header ──────────────────────────────────────────────────────────────────
st.markdown("""
<div class="vault-header">
  <h1>VAULT</h1>
  <p>Secure Banking System</p>
</div>
""", unsafe_allow_html=True)

# ─── Tabs ─────────────────────────────────────────────────────────────────────
tabs = st.tabs(["✦ CREATE", "↓ DEPOSIT", "↑ WITHDRAW", "◎ DETAILS", "✎ UPDATE", "✕ DELETE"])


# ═══════════════════════════════════════════════════════════════════════════════
# TAB 1 — CREATE ACCOUNT
# ═══════════════════════════════════════════════════════════════════════════════
with tabs[0]:
    st.markdown('<span class="section-label">Open New Account</span>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        name   = st.text_input("Full Name",  placeholder="Ada Lovelace",      key="c_name")
    with col2:
        age    = st.number_input("Age", min_value=1, max_value=120, value=18,  key="c_age")

    col3, col4 = st.columns(2)
    with col3:
        email  = st.text_input("Email Address", placeholder="ada@example.com", key="c_email")
    with col4:
        mobile = st.text_input("Mobile Number", placeholder="9876543210",      key="c_mobile")

    col5, col6 = st.columns(2)
    with col5:
        pin    = st.number_input("4-Digit PIN",     min_value=1000, max_value=9999, key="c_pin")
    with col6:
        pin2   = st.number_input("Confirm PIN",     min_value=1000, max_value=9999, key="c_pin2")

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("OPEN ACCOUNT", key="btn_create"):
        errors = []
        if not name.strip():
            errors.append("Name cannot be empty.")
        if age < 12:
            errors.append("Minimum age is 12.")
        if not email.strip() or "@" not in email:
            errors.append("Enter a valid email address.")
        if not mobile.strip() or not mobile.strip().isdigit() or len(mobile.strip()) < 10:
            errors.append("Enter a valid 10-digit mobile number.")
        if pin != pin2:
            errors.append("PINs do not match.")

        if errors:
            for e in errors:
                st.error(e)
        else:
            acc_no = generate_account_no()
            new_user = {
                "name":        name.strip(),
                "age":         age,
                "Email":       email.strip(),
                "mobile":      mobile.strip(),
                "Account no.": acc_no,
                "pin_hash":    hash_pin(pin),
                "balance":     0,
            }
            data.append(new_user)
            save_data(data)
            st.session_state.data = data

            st.success("Account created successfully!")
            st.markdown(f"""
            <div class="card card-accent" style="margin-top:1rem;">
              <div class="balance-label">Your Account Number</div>
              <div class="acc-pill">{acc_no}</div>
              <p style="font-size:0.7rem;color:#5a5a6e;margin-top:0.8rem;margin-bottom:0;">
                Save this — you'll need it to access your account.
              </p>
            </div>
            """, unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# TAB 2 — DEPOSIT
# ═══════════════════════════════════════════════════════════════════════════════
with tabs[1]:
    st.markdown('<span class="section-label">Deposit Funds</span>', unsafe_allow_html=True)

    d_acc    = st.text_input("Account Number", key="d_acc",    placeholder="XXXX00000000")
    d_pin    = st.number_input("PIN",   min_value=1000, max_value=9999, key="d_pin")
    d_amount = st.number_input("Amount (₹)", min_value=1,               key="d_amount")

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("DEPOSIT", key="btn_deposit"):
        user = find_user(data, d_acc.strip().upper(), d_pin)
        if not user:
            st.error("Account not found or PIN incorrect.")
        else:
            user["balance"] += d_amount
            save_data(data)
            st.session_state.data = data
            st.success(f"₹{d_amount:,} deposited successfully.")
            st.markdown(f"""
            <div class="card card-accent">
              <div class="balance-label">New Balance</div>
              <div class="balance-display">₹{user['balance']:,}</div>
            </div>
            """, unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# TAB 3 — WITHDRAW
# ═══════════════════════════════════════════════════════════════════════════════
with tabs[2]:
    st.markdown('<span class="section-label">Withdraw Funds</span>', unsafe_allow_html=True)

    w_acc    = st.text_input("Account Number", key="w_acc",    placeholder="XXXX00000000")
    w_pin    = st.number_input("PIN",   min_value=1000, max_value=9999, key="w_pin")
    w_amount = st.number_input("Amount (₹)", min_value=1,               key="w_amount")

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("WITHDRAW", key="btn_withdraw"):
        user = find_user(data, w_acc.strip().upper(), w_pin)
        if not user:
            st.error("Account not found or PIN incorrect.")
        elif w_amount > user["balance"]:
            st.error(f"Insufficient balance. Available: ₹{user['balance']:,}")
        else:
            user["balance"] -= w_amount
            save_data(data)
            st.session_state.data = data
            st.success(f"₹{w_amount:,} withdrawn successfully.")
            st.markdown(f"""
            <div class="card card-accent">
              <div class="balance-label">Remaining Balance</div>
              <div class="balance-display">₹{user['balance']:,}</div>
            </div>
            """, unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# TAB 4 — ACCOUNT DETAILS
# ═══════════════════════════════════════════════════════════════════════════════
with tabs[3]:
    st.markdown('<span class="section-label">Account Details</span>', unsafe_allow_html=True)

    s_acc = st.text_input("Account Number", key="s_acc", placeholder="XXXX00000000")
    s_pin = st.number_input("PIN", min_value=1000, max_value=9999, key="s_pin")

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("VIEW DETAILS", key="btn_show"):
        user = find_user(data, s_acc.strip().upper(), s_pin)
        if not user:
            st.error("Account not found or PIN incorrect.")
        else:
            st.markdown(f"""
            <div class="card card-accent">
              <div class="balance-label">Balance</div>
              <div class="balance-display">₹{user['balance']:,}</div>
            </div>
            <div class="card" style="margin-top:0.75rem;">
              <div class="detail-row">
                <span class="detail-key">Name</span>
                <span class="detail-val">{user['name']}</span>
              </div>
              <div class="detail-row">
                <span class="detail-key">Age</span>
                <span class="detail-val">{user['age']}</span>
              </div>
              <div class="detail-row">
                <span class="detail-key">Email</span>
                <span class="detail-val">{user['Email']}</span>
              </div>
              <div class="detail-row">
                <span class="detail-key">Mobile</span>
                <span class="detail-val">{user['mobile']}</span>
              </div>
              <div class="detail-row">
                <span class="detail-key">Account No.</span>
                <span class="detail-val" style="letter-spacing:0.15em;">{user['Account no.']}</span>
              </div>
            </div>
            """, unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# TAB 5 — UPDATE DETAILS
# ═══════════════════════════════════════════════════════════════════════════════
with tabs[4]:
    st.markdown('<span class="section-label">Update Account Details</span>', unsafe_allow_html=True)
    st.caption("Leave fields blank to keep existing values. Balance, account number and age cannot be changed.")

    u_acc  = st.text_input("Account Number", key="u_acc",  placeholder="XXXX00000000")
    u_pin  = st.number_input("Current PIN",  min_value=1000, max_value=9999, key="u_pin")

    st.markdown("<div style='height:0.25rem'></div>", unsafe_allow_html=True)

    col_a, col_b = st.columns(2)
    with col_a:
        u_name   = st.text_input("New Name (optional)",   key="u_name",   placeholder="Leave blank to skip")
        u_mobile = st.text_input("New Mobile (optional)", key="u_mobile", placeholder="Leave blank to skip")
    with col_b:
        u_email  = st.text_input("New Email (optional)",  key="u_email",  placeholder="Leave blank to skip")

    col_p1, col_p2 = st.columns(2)
    with col_p1:
        u_new_pin  = st.text_input("New PIN (optional)",  key="u_newpin",  placeholder="4 digits",   max_chars=4)
    with col_p2:
        u_new_pin2 = st.text_input("Confirm New PIN",     key="u_newpin2", placeholder="Repeat PIN", max_chars=4)

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("SAVE CHANGES", key="btn_update"):
        user = find_user(data, u_acc.strip().upper(), u_pin)
        if not user:
            st.error("Account not found or PIN incorrect.")
        else:
            ok = True
            if u_email.strip() and "@" not in u_email:
                st.error("Invalid email address."); ok = False
            if u_mobile.strip() and (not u_mobile.strip().isdigit() or len(u_mobile.strip()) < 10):
                st.error("Mobile must be at least 10 digits."); ok = False
            if u_new_pin.strip():
                if not u_new_pin.isdigit() or len(u_new_pin) != 4:
                    st.error("New PIN must be exactly 4 digits."); ok = False
                elif u_new_pin != u_new_pin2:
                    st.error("New PINs do not match."); ok = False

            if ok:
                if u_name.strip():   user["name"]     = u_name.strip()
                if u_email.strip():  user["Email"]     = u_email.strip()
                if u_mobile.strip(): user["mobile"]    = u_mobile.strip()
                if u_new_pin.strip(): user["pin_hash"] = hash_pin(int(u_new_pin))
                save_data(data)
                st.session_state.data = data
                st.success("Account updated successfully.")


# ═══════════════════════════════════════════════════════════════════════════════
# TAB 6 — DELETE ACCOUNT
# ═══════════════════════════════════════════════════════════════════════════════
with tabs[5]:
    st.markdown('<span class="section-label">Close Account</span>', unsafe_allow_html=True)

    st.markdown("""
    <div class="card card-danger">
      <p style="color:#ff6666;font-size:0.75rem;margin:0;letter-spacing:0.05em;">
        ⚠ This action is permanent and cannot be undone.
        Please withdraw all funds before closing.
      </p>
    </div>
    """, unsafe_allow_html=True)

    del_acc     = st.text_input("Account Number", key="del_acc", placeholder="XXXX00000000")
    del_pin     = st.number_input("PIN", min_value=1000, max_value=9999, key="del_pin")
    del_confirm = st.checkbox("I understand this is permanent and irreversible", key="del_chk")

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("CLOSE ACCOUNT", key="btn_delete"):
        if not del_confirm:
            st.warning("Please tick the confirmation checkbox first.")
        else:
            user = find_user(data, del_acc.strip().upper(), del_pin)
            if not user:
                st.error("Account not found or PIN incorrect.")
            elif user["balance"] > 0:
                st.error(f"Withdraw your remaining balance of ₹{user['balance']:,} before closing.")
            else:
                data.remove(user)
                save_data(data)
                st.session_state.data = data
                st.success("Account closed. Thank you for banking with VAULT.")

# ─── Footer ──────────────────────────────────────────────────────────────────
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
<div style="text-align:center;color:#2a2a3e;font-size:0.6rem;letter-spacing:0.3em;text-transform:uppercase;">
  VAULT BANKING SYSTEM · SECURE · RELIABLE
</div>
""", unsafe_allow_html=True)