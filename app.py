import streamlit as st
import random
from janome.tokenizer import Tokenizer

# --- AIロジック部分 ---
def build_model(text):
    t = Tokenizer()
    words = [token.surface for token in t.tokenize(text)]
    model = {}
    for i in range(len(words) - 2):
        w1, w2, w3 = words[i], words[i+1], words[i+2]
        if (w1, w2) not in model:
            model[(w1, w2)] = []
        model[(w1, w2)].append(w3)
    return model

def generate_sentence(model, max_len=30):
    if not model: return "データが足りません。"
    state = random.choice(list(model.keys()))
    sentence = list(state)
    for _ in range(max_len):
        if state not in model: break
        next_word = random.choice(model[state])
        sentence.append(next_word)
        state = (sentence[-2], sentence[-1])
        if next_word in ["。", "！", "？"]: break
    return "".join(sentence)

# --- 画面レイアウト部分 ---
st.set_page_config(page_title="俺の名言AIメーカー", page_icon="✍️")
st.title("✨ 俺の名言AI生成アプリ")

# サイドバーで名言データを編集できるようにする
st.sidebar.header("学習データの管理")
default_text = "昨日の自分は、今日の自分へのギフトだ。\nコーヒーを淹れる時間は、魂の洗濯である。\n完璧を目指すより、まずは終わらせろ。"
input_text = st.sidebar.text_area("ここに自分の言葉を1行ずつ入力:", value=default_text, height=300)

if st.button("🔥 名言を生成する"):
    if len(input_text.strip()) < 10:
        st.warning("もう少し文章を入力してくれないと、俺の魂が乗り移らないぜ。")
    else:
        with st.spinner('思考中...'):
            model = build_model(input_text)
            quote = generate_sentence(model)
            
            # カッコよく表示
            st.markdown(f"""
            <div style="padding:20px; border-radius:10px; border:2px solid #555; background-color:#f9f9f9; text-align:center;">
                <h2 style="color:#333;">「 {quote} 」</h2>
            </div>
            """, unsafe_allow_html=True)
            
            st.balloons() # お祝いのエフェクト
