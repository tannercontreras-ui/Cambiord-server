import streamlit as st

st.set_page_config(page_title="CambioRD Pro", layout="wide")

# ---------------- USUARIO ADMIN ----------------
ADMIN_USER = "admin"
ADMIN_PASS = "admin123"

# ---------------- SESSION STATE ----------------
if "logged" not in st.session_state:
    st.session_state.logged = False

if "balance" not in st.session_state:
    st.session_state.balance = 15000

# ---------------- LOGIN ----------------
def login():
    st.title("🔐 Login Admin - CambioRD")

    user = st.text_input("Usuario")
    password = st.text_input("Contraseña", type="password")

    if st.button("Entrar"):
        if user == ADMIN_USER and password == ADMIN_PASS:
            st.session_state.logged = True
            st.rerun()
        else:
            st.error("Usuario o contraseña incorrectos")

# ---------------- PANEL PRINCIPAL ----------------
def dashboard():

    tasas = {
        "Zelle": 59.10,
        "PayPal": 57.80,
        "Wise": 58.95,
        "Payoneer": 58.40,
        "USDT": 59.30
    }

    st.title("💵 CambioRD Pro - Panel Admin")

    # ---------------- BALANCE ----------------
    st.metric(
        "💰 Balance actual",
        f"RD$ {st.session_state.balance:,.2f}"
    )

    st.divider()

    # ---------------- MEJOR TASA ----------------
    mejor = max(tasas, key=tasas.get)
    st.success(f"🏆 Mejor tasa: {mejor} → RD$ {tasas[mejor]}")

    # ---------------- TASAS ----------------
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📊 Métodos Digitales")
        for k, v in tasas.items():
            st.write(f"**{k}** → RD$ {v}")

    with col2:
        st.subheader("💱 Conversor USD → DOP")

        usd = st.number_input("USD", min_value=0.0)

        if st.button("Convertir"):
            resultado = usd * tasas["USDT"]
            st.success(f"💰 RD$ {resultado:,.2f}")

    st.divider()

    # ---------------- ACCIONES ADMIN ----------------
    st.subheader("⚙️ Acciones Admin")

    if st.button("➕ Sumar RD$1,000"):
        st.session_state.balance += 1000
        st.rerun()

    if st.button("➖ Restar RD$1,000"):
        st.session_state.balance -= 1000
        st.rerun()

    st.divider()

    if st.button("Cerrar sesión"):
        st.session_state.logged = False
        st.rerun()

# ---------------- CONTROL ----------------
if not st.session_state.logged:
    login()
else:
    dashboard()