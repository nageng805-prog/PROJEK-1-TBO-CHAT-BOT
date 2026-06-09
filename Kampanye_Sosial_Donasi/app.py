import streamlit as st
import pandas as pd
import sqlite3
import os

from fsm import ChatbotFSM

# ================= PAGE CONFIG =================

st.set_page_config(
    page_title="Social Donation Chatbot",
    page_icon="💙",
    layout="wide"
)

# ================= FOLDER DATABASE =================

os.makedirs("data", exist_ok=True)

# ================= CUSTOM CSS =================

st.markdown("""
<style>

.main {
    background-color: #0E1117;
    color: white;
}

.block-container {
    padding-top: 2rem;
}

.card {
    padding: 20px;
    border-radius: 20px;
    background: #1E1E1E;
    margin-bottom: 20px;
    box-shadow: 0px 0px 15px rgba(255,255,255,0.08);
}

.big-font {
    font-size: 28px;
    font-weight: bold;
    color: white;
}

.small-font {
    font-size: 14px;
    color: #BBBBBB;
}

</style>
""", unsafe_allow_html=True)

# ================= DATABASE =================

conn = sqlite3.connect("data/donasi.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS donasi (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nama TEXT,
    kampanye TEXT,
    nominal INTEGER,
    metode TEXT
)
""")

conn.commit()

# ================= AMBIL DATA =================

try:

    df = pd.read_sql_query(
        "SELECT * FROM donasi",
        conn
    )

except:

    df = pd.DataFrame(
        columns=[
            "id",
            "nama",
            "kampanye",
            "nominal",
            "metode"
        ]
    )

# ================= HITUNG TOTAL =================

if len(df) > 0:

    total = int(df["nominal"].sum())

    total_donatur = len(df)

else:

    total = 0

    total_donatur = 0

# ================= TARGET =================

TARGET = 50000000

progress = total / TARGET

if progress > 1:
    progress = 1.0

persen = int(progress * 100)

# ================= SIDEBAR =================

st.sidebar.title("💙 Social Donation")

menu = st.sidebar.radio(
    "Pilih Menu",
    [
        "Dashboard",
        "Chatbot",
        "Tambah Donasi",
        "Riwayat Donasi"
    ]
)

st.sidebar.markdown("---")

st.sidebar.success("🟢 Sistem Aktif")

# ================= DASHBOARD =================

if menu == "Dashboard":

    st.title("🌍 Dashboard Kampanye Sosial")

    col1, col2, col3 = st.columns(3)

    # ================= CARD 1 =================

    with col1:

        st.markdown(
            f"""
<div class="card">

<div class="big-font">
Rp {total:,}
</div>

<div class="small-font">
Total Donasi
</div>

</div>
""",
            unsafe_allow_html=True
        )

    # ================= CARD 2 =================

    with col2:

        st.markdown(
            f"""
<div class="card">

<div class="big-font">
{total_donatur}
</div>

<div class="small-font">
Total Donatur
</div>

</div>
""",
            unsafe_allow_html=True
        )

    # ================= CARD 3 =================

    with col3:

        st.markdown(
            f"""
<div class="card">

<div class="big-font">
{persen}%
</div>

<div class="small-font">
Progress Target
</div>

</div>
""",
            unsafe_allow_html=True
        )

    # ================= PROGRESS =================

    st.markdown("## 📈 Progress Donasi")

    st.progress(progress)

    st.write(f"Target Donasi : Rp {TARGET:,}")

    # ================= KAMPANYE =================

    st.markdown("## 📢 Kampanye Aktif")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
<div class="card">
<h3>🌊 Donasi Banjir</h3>
<p>Membantu korban banjir.</p>
<p><b>Target:</b> Rp50.000.000</p>
</div>
""", unsafe_allow_html=True)

    with c2:
        st.markdown("""
<div class="card">
<h3>📚 Pendidikan Anak</h3>
<p>Bantuan pendidikan anak.</p>
<p><b>Target:</b> Rp30.000.000</p>
</div>
""", unsafe_allow_html=True)

    with c3:
        st.markdown("""
<div class="card">
<h3>🏠 Panti Asuhan</h3>
<p>Bantuan kebutuhan panti.</p>
<p><b>Target:</b> Rp20.000.000</p>
</div>
""", unsafe_allow_html=True)

# ================= CHATBOT =================

elif menu == "Chatbot":

    st.title("💬 Chatbot Donasi Sosial")

    st.markdown("""
<div class="card">
Selamat datang di chatbot kampanye sosial ❤️
</div>
""", unsafe_allow_html=True)

    # ================= SESSION =================

    if "bot" not in st.session_state:

        st.session_state.bot = ChatbotFSM()

    if "messages" not in st.session_state:

        st.session_state.messages = []

    # ================= INPUT =================

    user_input = st.chat_input(
        "Ketik pesan..."
    )

    # ================= RESPONSE =================

    if user_input:

        response = st.session_state.bot.process(
            user_input
        )

        st.session_state.messages.append(
            ("user", user_input)
        )

        st.session_state.messages.append(
            ("assistant", response)
        )

        st.rerun()

    # ================= TAMPILKAN CHAT =================

    for sender, msg in st.session_state.messages:

        with st.chat_message(sender):

            st.write(msg)

# ================= TAMBAH DONASI =================

elif menu == "Tambah Donasi":

    st.title("💙 Form Donasi")

    nama = st.text_input("Nama Donatur")

    kampanye = st.selectbox(
        "Pilih Kampanye",
        [
            "Donasi Banjir",
            "Pendidikan Anak",
            "Panti Asuhan"
        ]
    )

    nominal = st.number_input(
        "Nominal Donasi",
        min_value=1000,
        step=1000
    )

    metode = st.selectbox(
        "Metode Pembayaran",
        [
            "Transfer Bank",
            "E-Wallet",
            "QRIS"
        ]
    )

    if st.button("Kirim Donasi"):

        cursor.execute("""
        INSERT INTO donasi
        (nama, kampanye, nominal, metode)
        VALUES (?, ?, ?, ?)
        """, (
            nama,
            kampanye,
            nominal,
            metode
        ))

        conn.commit()

        st.success("Donasi berhasil ditambahkan!")

        st.rerun()

# ================= RIWAYAT DONASI =================

elif menu == "Riwayat Donasi":

    st.title("📁 Riwayat Donasi")

    if len(df) > 0:

        search = st.text_input(
            "🔍 Cari Nama Donatur"
        )

        if search:

            df = df[
                df["nama"].str.contains(
                    search,
                    case=False
                )
            ]

        # ================= FORMAT RUPIAH =================

        df["nominal"] = df["nominal"].apply(
            lambda x: f"Rp {x:,}"
        )

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.warning("Belum ada data donasi")

# ================= CLOSE DATABASE =================

conn.close()