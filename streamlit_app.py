import streamlit as st

# --- 共通のバッドUI用スタイル設定 ---
st.markdown("""
    <style>
    /* 1枚目用の「ボタンに見える箱」 */
    .fake-button {
        display: block; width: 100%; padding: 15px; margin: 10px 0;
        border-radius: 10px; color: white; font-weight: bold; font-size: 1.2rem;
    }
    .blue-box { background-color: #00acee; }
    .green-box { background-color: #92d050; }
    .orange-box { background-color: #ffc000; }

    /* 2枚目用の「見えにくい入力欄」 */
    .stTextInput input {
        border: none !important;
        border-bottom: 1px solid #ccc !important;
        background-color: transparent !important;
    }
    
    /* リンクに見せかけたボタンの装飾 */
    .stButton button {
        background: none !important;
        border: none !important;
        padding: 0 !important;
        color: #0066cc !important;
        text-decoration: underline !important;
        cursor: pointer !important;
        font-size: 16px !important;
    }
    </style>
    """, unsafe_allow_html=True)

# --- ページ遷移の管理 ---
if 'page' not in st.session_state:
    st.session_state.page = 'step1'

# --- 1枚目：ご利用の流れ（初見殺し） ---
if st.session_state.page == 'step1':
    st.subheader("📖 販売日時・営業時間")
    st.warning("※2026年前期教科書販売は4月17日（金）に終了いたしました。")
    
    st.write("---")
    st.subheader("🏢 教科書販売会場　ご利用の流れ")
    
    # クリックできそうでできない箱
    st.markdown('<div class="fake-button blue-box">来店予約</div>', unsafe_allow_html=True)
    st.markdown('<div class="fake-button green-box">本サイトにて「注文番号」を発行</div>', unsafe_allow_html=True)
    st.markdown('<div class="fake-button orange-box">ご予約日にご来店</div>', unsafe_allow_html=True)

    st.write("---")
    st.subheader("📖 来店予約をする")
    
    # 唯一の正解（でもただのテキストリンクに見える）
    if st.button("教科書販売会場 来店予約サイト"):
        st.session_state.page = 'step2'
        st.rerun()

    st.info("☆来店予約で、列に並ばずに教科書購入できます")

# --- 2枚目：予約フォーム（地獄の入力） ---
elif st.session_state.page == 'step2':
    st.title("予約情報入力")
    
    # 成功メッセージっぽい色のエラー
    st.error("システムは正常に待機しています（エラーコード: 0x0000）")

    st.text_input(" ", placeholder="お名前（名字と名前の間にスペースを入れないでください）")
    st.text_input("  ", placeholder="電話番号（090-1234-5678）※ハイフンは全角のみ")
    
    st.selectbox("希望する教科書の種類", ["選択してください", "その他", "理系専門", "文系一般"])
    
    st.checkbox("すべての規約に同意したとみなします")

    # 右端に寄った紛らわしい送信ボタン
    col1, col2 = st.columns([3, 1])
    with col2:
        if st.button("送信 (SUBMIT)"):
            st.warning("タイムアウトしました。ブラウザを閉じて最初からやり直してください。")
            if st.button("最初に戻る"):
                st.session_state.page = 'step1'
                st.rerun()
