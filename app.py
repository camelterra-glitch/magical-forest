# app.py
# まほうのもりへのぼうけん ― メインアプリ
#
# 【画面の種類】
#   "top"    : タイトル画面（ゲーム開始ボタン）
#   "game"   : ゲーム中（ストーリーと選択肢を表示）
#   "ending" : 結末画面（エンディングと「もう一度」ボタン）

import streamlit as st
from story import get_scene, get_start_scene_id

# ──────────────────────────────────────────
# ページ設定
# ──────────────────────────────────────────
st.set_page_config(
    page_title="まほうのもりへのぼうけん",
    page_icon="🌲",
    layout="centered",
)

# ──────────────────────────────────────────
# カスタムCSS（絵本風デザイン）
# ──────────────────────────────────────────
st.markdown("""
<style>
/* Google Fonts：タイトル用に丸みのある日本語フォント */
@import url('https://fonts.googleapis.com/css2?family=Kaisei+Decol:wght@400;700&display=swap');

/* 背景：やわらかい空色のグラデーション */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(160deg, #e8f4fd 0%, #d4eaf7 40%, #e4f0e8 100%);
    min-height: 100vh;
}

/* メインコンテンツ幅を制限して読みやすく */
[data-testid="stMainBlockContainer"] {
    max-width: 680px;
    margin: 0 auto;
    padding: 1rem 1.5rem 3rem;
}

/* ヘッダーを非表示 */
[data-testid="stHeader"] { display: none; }

/* タイトルフォント */
h1 {
    font-family: 'Kaisei Decol', serif !important;
    color: #2d6a4f !important;
    text-align: center;
    font-size: 2rem !important;
    line-height: 1.5 !important;
    text-shadow: 2px 2px 0px rgba(255,255,255,0.8);
}

/* 絵本カード：ストーリーを表示する白い紙 */
.book-card {
    background: rgba(255, 255, 255, 0.85);
    border-radius: 20px;
    padding: 2rem 2rem 1.5rem;
    margin: 1rem 0 1.5rem;
    box-shadow:
        0 4px 0px #b5d5c5,
        0 6px 20px rgba(0,0,0,0.08);
    border: 2px solid rgba(255,255,255,0.9);
}

/* 場面タイトル */
.scene-title {
    font-family: 'Kaisei Decol', serif;
    font-size: 1.2rem;
    font-weight: 700;
    color: #1a5276;
    margin-bottom: 0.3rem;
}

/* 絵文字（大きく中央に） */
.scene-image {
    font-size: 72px;
    text-align: center;
    display: block;
    margin: 0.5rem 0 1rem;
    line-height: 1;
}

/* ストーリー本文 */
.scene-text {
    font-size: 1.1rem;
    line-height: 2.0;
    color: #2c3e50;
    white-space: pre-wrap;
    font-family: 'Kaisei Decol', serif;
}

/* 選択肢ラベル */
.choice-label {
    font-size: 1rem;
    font-weight: 700;
    color: #1a5276;
    margin: 1.2rem 0 0.4rem;
    font-family: 'Kaisei Decol', serif;
}

/* ボタンのスタイル上書き */
[data-testid="stButton"] > button {
    background: linear-gradient(135deg, #52b788 0%, #2d6a4f 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: 50px !important;
    padding: 0.7rem 1.5rem !important;
    font-size: 1.05rem !important;
    font-family: 'Kaisei Decol', serif !important;
    font-weight: 700 !important;
    box-shadow: 0 4px 0px #1a5234, 0 6px 15px rgba(45,106,79,0.3) !important;
    transition: all 0.15s ease !important;
    width: 100% !important;
    cursor: pointer !important;
    letter-spacing: 0.03em !important;
}

[data-testid="stButton"] > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 0px #1a5234, 0 8px 20px rgba(45,106,79,0.35) !important;
}

[data-testid="stButton"] > button:active {
    transform: translateY(2px) !important;
    box-shadow: 0 2px 0px #1a5234, 0 3px 10px rgba(45,106,79,0.25) !important;
}

/* 進行状況テキスト */
.progress-text {
    font-size: 0.85rem;
    color: #6b8f71;
    text-align: center;
    margin-bottom: 0.5rem;
    font-family: 'Kaisei Decol', serif;
}

/* プログレスバーの色 */
[data-testid="stProgress"] > div > div {
    background: linear-gradient(90deg, #52b788, #2d6a4f) !important;
}

/* エンディングカード：金色の縁取り */
.ending-card {
    background: linear-gradient(135deg, #fffdf0 0%, #fff8e1 100%);
    border-radius: 20px;
    padding: 2rem;
    margin: 1rem 0 1.5rem;
    box-shadow:
        0 4px 0px #c9a227,
        0 6px 20px rgba(201,162,39,0.2);
    border: 2px solid #f0d060;
    text-align: center;
}

/* エンディングタイトル */
.ending-title {
    font-family: 'Kaisei Decol', serif;
    font-size: 1.4rem;
    font-weight: 700;
    color: #7d5a00;
    margin-bottom: 1rem;
}

/* エンディング本文 */
.ending-text {
    font-size: 1.1rem;
    line-height: 2.0;
    color: #4a3000;
    white-space: pre-wrap;
    font-family: 'Kaisei Decol', serif;
    text-align: left;
}

/* 「もう一度」ボタンだけ色を変える */
.restart-btn [data-testid="stButton"] > button {
    background: linear-gradient(135deg, #f4a261 0%, #e76f51 100%) !important;
    box-shadow: 0 4px 0px #c1440e, 0 6px 15px rgba(231,111,81,0.3) !important;
}
.restart-btn [data-testid="stButton"] > button:hover {
    box-shadow: 0 6px 0px #c1440e, 0 8px 20px rgba(231,111,81,0.35) !important;
}

/* タイトル画面の装飾テキスト */
.subtitle {
    text-align: center;
    color: #52796f;
    font-size: 1rem;
    margin: -0.5rem 0 1.5rem;
    font-family: 'Kaisei Decol', serif;
}

/* 区切り線を非表示 */
hr { display: none !important; }
</style>
""", unsafe_allow_html=True)


# ──────────────────────────────────────────
# セッション状態の初期化
# ──────────────────────────────────────────
def init_state():
    """セッション変数を初期値で作成する（まだない場合だけ）"""
    defaults = {
        "screen": "top",         # 現在の画面
        "current_scene_id": None, # 現在の場面ID
        "history": [],            # 選んだ選択肢の履歴（例: ["✨ ひかる みちを…"]）
        "step": 0,                # 何場面目か（0始まり）
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val


# ──────────────────────────────────────────
# ヘルパー関数
# ──────────────────────────────────────────
def start_game():
    """ゲームを最初から始める"""
    st.session_state.screen = "game"
    st.session_state.current_scene_id = get_start_scene_id()
    st.session_state.history = []
    st.session_state.step = 0


def choose(choice: dict):
    """選択肢を選んだときの処理"""
    # 選んだラベルを履歴に追加
    st.session_state.history.append(choice["label"])
    # 次の場面に移動
    st.session_state.current_scene_id = choice["next"]
    st.session_state.step += 1

    # 次の場面が結末かどうか確認して画面を切り替える
    next_scene = get_scene(choice["next"])
    if next_scene and next_scene["is_ending"]:
        st.session_state.screen = "ending"


def go_to_top():
    """タイトル画面に戻る"""
    st.session_state.screen = "top"


# ──────────────────────────────────────────
# 画面1：タイトル画面
# ──────────────────────────────────────────
def show_top():
    """タイトル画面を表示する"""
    st.title("まほうのもりへの\nぼうけん")
    st.markdown('<p class="subtitle">ふしぎなもりで、きみだけの ぼうけんが はじまる！</p>',
                unsafe_allow_html=True)

    # タイトルカード
    st.markdown("""
    <div class="book-card" style="text-align:center;">
        <span class="scene-image">🌲✨🧚</span>
        <p class="scene-text" style="text-align:center;">
            あるひ、きみは まほうの もりの<br>
            いりぐちに やってきた。<br><br>
            どんな ぼうけんが まっているかな？<br>
            えらんだ こたえで おはなしが かわるよ！
        </p>
    </div>
    """, unsafe_allow_html=True)

    # ゲーム開始ボタン
    if st.button("🌟 ぼうけんを はじめる！"):
        start_game()
        st.rerun()


# ──────────────────────────────────────────
# 画面2：ゲーム画面
# ──────────────────────────────────────────
def show_game():
    """ゲーム中の画面を表示する"""
    scene_id = st.session_state.current_scene_id
    scene = get_scene(scene_id)

    # 場面データが見つからない場合のエラー処理
    if scene is None:
        st.error(f"場面が見つかりません（ID: {scene_id}）")
        if st.button("タイトルに戻る"):
            go_to_top()
            st.rerun()
        return

    # ── 進行状況バー（全3ステップ）──
    # step=0,1,2 の3段階で進む（step3で ending に遷移済みのため）
    total_steps = 3
    progress = st.session_state.step / total_steps
    st.markdown(f'<p class="progress-text">🗺️ ばめん {st.session_state.step + 1} / {total_steps}</p>',
                unsafe_allow_html=True)
    st.progress(progress)

    # ── ストーリーカード ──
    st.markdown(f"""
    <div class="book-card">
        <p class="scene-title">📖 {scene['title']}</p>
        <span class="scene-image">{scene['image']}</span>
        <p class="scene-text">{scene['text']}</p>
    </div>
    """, unsafe_allow_html=True)

    # ── 選択肢ボタン ──
    st.markdown('<p class="choice-label">👇 どうする？</p>', unsafe_allow_html=True)

    for i, choice in enumerate(scene["choices"]):
        if st.button(choice["label"], key=f"choice_{i}"):
            choose(choice)
            st.rerun()

    # ── タイトルに戻るリンク ──
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🏠 タイトルにもどる"):
        go_to_top()
        st.rerun()


# ──────────────────────────────────────────
# 画面3：エンディング画面
# ──────────────────────────────────────────
def show_ending():
    """エンディング画面を表示する"""
    scene_id = st.session_state.current_scene_id
    scene = get_scene(scene_id)

    if scene is None:
        st.error(f"場面が見つかりません（ID: {scene_id}）")
        if st.button("タイトルに戻る"):
            go_to_top()
            st.rerun()
        return

    # ── タイトル ──
    st.title("🎉 おはなし おわり！")

    # ── エンディングカード ──
    st.markdown(f"""
    <div class="ending-card">
        <p class="ending-title">{scene['image']} {scene['title']}</p>
        <p class="ending-text">{scene['text']}</p>
    </div>
    """, unsafe_allow_html=True)

    # ── 選んだ道のりを表示 ──
    if st.session_state.history:
        with st.expander("📜 きみが えらんだ みち"):
            for i, label in enumerate(st.session_state.history):
                st.write(f"　ばめん {i + 1}：{label}")

    st.markdown("<br>", unsafe_allow_html=True)

    # ── ボタン2つ：もう一度 ／ タイトルへ ──
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="restart-btn">', unsafe_allow_html=True)
        if st.button("🔄 もう いちど あそぶ"):
            start_game()
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
    with col2:
        if st.button("🏠 タイトルに もどる"):
            go_to_top()
            st.rerun()


# ──────────────────────────────────────────
# 初期化 ＆ 画面の切り替え
# ──────────────────────────────────────────
init_state()

screen = st.session_state.screen

if screen == "top":
    show_top()
elif screen == "game":
    show_game()
elif screen == "ending":
    show_ending()
