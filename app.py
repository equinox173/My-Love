import streamlit as st

st.set_page_config(
    page_title="Untuk Raraku Tersayang ❤️",
    page_icon="❤️",
    layout="wide"
)

# =====================
# STYLE / BACKGROUND
# =====================
st.markdown("""
<style>

/* Background malam romantis */
.stApp {
    background: radial-gradient(circle at top,
        #1b0033 0%,
        #0b1026 45%,
        #05010f 100%
    );
}

/* Pastikan konten selalu di atas */
.block-container {
    position: relative;
    z-index: 10;
}

/* Judul */
.title {
    text-align: center;
    font-size: 60px;
    font-weight: bold;
    color: #ff4d6d;
    margin-top: 20px;
}

/* Subtitle */
.subtitle {
    text-align: center;
    font-size: 20px;
    color: #ffd6e0;
    margin-bottom: 20px;
}

/* Card surat */
.card {
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid rgba(255,255,255,0.15);
    padding: 30px;
    border-radius: 20px;
    backdrop-filter: blur(10px);
    color: white;
    max-width: 800px;
    margin: auto;
}

/* HEART jatuh */
.heart {
    position: fixed;
    top: -50px;
    pointer-events: none;
    z-index: 1; /* penting: di belakang teks */
    animation-name: fall;
    animation-timing-function: linear;
    animation-iteration-count: infinite;
}

/* animasi jatuh */
@keyframes fall {
    from {
        transform: translateY(-50px);
        opacity: 1;
    }
    to {
        transform: translateY(110vh);
        opacity: 0;
    }
}

</style>
""", unsafe_allow_html=True)

# =====================
# HEART ANIMATION (FIXED AREA)
# =====================
hearts = ["❤️", "💖", "💕", "💗", "💘"]

heart_html = ""

for i in range(60):
    left = (i * 2) % 100

    # hindari area tengah biar teks tidak ketutup
    if 30 < left < 70:
        continue

    heart_html += f"""
    <div class="heart"
         style="
            left:{left}%;
            font-size:{18 + (i%6)*6}px;
            animation-duration:{5 + (i%5)}s;
            animation-delay:-{i*0.4}s;
         ">
         {hearts[i % len(hearts)]}
    </div>
    """

st.markdown(heart_html, unsafe_allow_html=True)

# =====================
# HEADER
# =====================
st.markdown("<div class='title'>Untuk Rara ❤️</div>", unsafe_allow_html=True)

st.markdown("""
<div class='subtitle'>
Halaman kecil ini dibuat dengan tulus untuk kamu
</div>
""", unsafe_allow_html=True)

# =====================
# SURAT
# =====================
st.markdown("""
<div class='card'>

# Halo cintaku cantikku ❤️

Mas mau menyampaikan sesuatu tentang perasaan Mas.

Mas hanya ingin Rara tahu:

Rara berarti untuk Mas.

Terima kasih sudah hadir di hidup Mas,
terima kasih untuk semua perhatian,
tawa, dan cerita yang kita udah jalani selama ini.

Kalau Rara lagi capek,
ingat Mas selalu ada di samping Rara.

Mas berharap Rara selalu bahagia,
selalu tersenyum,
dan selalu merasa cukup.

### Mas sayang Rara ❤️

</div>
""", unsafe_allow_html=True)

st.write("")

# =====================
# BUTTON SURPRISE
# =====================
if st.button("🎁 Klik untuk kejutan"):
    st.balloons()

    st.success("""
Rara ❤️

Rara bukan hanya spesial.
Rara adalah bagian penting dari hidup Mas.

Terima kasih sudah ada di dunia ini. ❤️
""")