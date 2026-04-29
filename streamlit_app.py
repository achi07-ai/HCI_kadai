import streamlit as st

# ページの設定
st.set_page_config(page_title="教科書販売サイト（？）", layout="centered")

# カスタムCSSで「ボタンに見えるけどただの箱」を再現
st.markdown("""
    <style>
    .fake-button {
        display: block;
        width: 100%;
        padding: 15px;
        margin: 10px 0;
        border-radius: 10px;
        color: white;
        font-weight: bold;
        text-align: left;
        font-size: 1.2rem;
        cursor: default; /* カーソルを指（ポインタ）にしないことで、さらに混乱を招く */
    }
    .blue-box { background-color: #00acee; }
    .green-box { background-color: #92d050; }
    .orange-box { background-color: #ffc000; }
    
    .real-link {
        color: #0066cc;
        text-decoration: underline;
        cursor: pointer;
        margin-top: 20px;
        display: inline-block;
    }
    </style>
    """, unsafe_allow_html=True)

# ヘッダー部分
st.subheader("📖 販売日時・営業時間")
st.warning("※2026年前期教科書販売は4月17日（金）に終了いたしました。")

st.write("---")

# メインコンテンツ：ご利用の流れ（ここがバッドUIの核心）
st.subheader("🏢 教科書販売会場　ご利用の流れ")

st.markdown('<div class="fake-button blue-box">来店予約</div>', unsafe_allow_html=True)
st.markdown('<div class="fake-button green-box">本サイトにて「注文番号」を発行</div>', unsafe_allow_html=True)
st.markdown('<div class="fake-button orange-box">ご予約日にご来店</div>', unsafe_allow_html=True)

st.write("---")

# 実際の操作場所
st.subheader("📖 来店予約をする")

# リンクをあえて小さく、下に配置
st.markdown('<a href="#" class="real-link">教科書販売会場 来店予約サイト</a>', unsafe_allow_html=True)

st.info("☆来店予約で、列に並ばずに教科書購入できます")
st.info("販売は予約の方から優先して行いますので、必ず来店予約をしてご来店ください")
