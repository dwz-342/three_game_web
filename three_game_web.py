import random
import streamlit as st

# ---------------------- 通用样式 ----------------------
st.markdown("""
<style>
.main { background-color:#207030; color:white; text-align:center; }
.card {
    display:inline-block;
    background:white;
    color:#222;
    padding:15px 20px;
    margin:4px;
    border-radius:6px;
    font-size:22px;
}
</style>
""", unsafe_allow_html=True)


# ---------------------- 游戏1：猜数字 ----------------------
def guess_num():
    if "gn_target" not in st.session_state:
        st.session_state.gn_target = random.randint(1, 100)
        st.session_state.gn_count = 0
        st.session_state.gn_msg = "我已经想好 1~100 的数字，你来猜！"

    st.subheader("🔢 游戏1 · 猜数字")
    st.info(st.session_state.gn_msg)

    inp = st.number_input("输入你猜的数字", min_value=1, max_value=100, step=1, key="gn_input")
    col1, col2 = st.columns(2)
    with col1:
        ok = st.button("确认猜测")
    with col2:
        reset_gn = st.button("重新开局")

    if ok:
        st.session_state.gn_count += 1
        if inp == st.session_state.gn_target:
            st.session_state.gn_msg = f"🎉 猜对了！一共猜了 {st.session_state.gn_count} 次"
        elif inp < st.session_state.gn_target:
            st.session_state.gn_msg = "小了！往大一点猜"
        else:
            st.session_state.gn_msg = "大了！往小一点猜"
        st.rerun()

    if reset_gn:
        st.session_state.gn_target = random.randint(1, 100)
        st.session_state.gn_count = 0
        st.session_state.gn_msg = "我已经想好 1~100 的数字，你来猜！"
        st.rerun()


# ---------------------- 游戏2：石头剪刀布 ----------------------
def rps():
    if "rps_msg" not in st.session_state:
        st.session_state.rps_msg = "请选择：石头、剪刀、布"
    if "rps_pc" not in st.session_state:
        st.session_state.rps_pc = ""

    st.subheader("✊✌️🖐 游戏2 · 石头剪刀布")
    choices = ["石头", "剪刀", "布"]
    user_choice = st.radio("你的选择", choices, horizontal=True)

    col1, col2 = st.columns(2)
    with col1:
        fight = st.button("对决")
    with col2:
        reset_rps = st.button("再来一局")

    if fight:
        pc = random.choice(choices)
        st.session_state.rps_pc = pc
        if user_choice == pc:
            st.session_state.rps_msg = "平局！"
        elif (user_choice == "石头" and pc == "剪刀") or \
             (user_choice == "剪刀" and pc == "布") or \
             (user_choice == "布" and pc == "石头"):
            st.session_state.rps_msg = "你赢啦！"
        else:
            st.session_state.rps_msg = "你输啦！"
        st.rerun()

    if st.session_state.rps_pc:
        st.write(f"电脑出：{st.session_state.rps_pc}")
    st.success(st.session_state.rps_msg)

    if reset_rps:
        st.session_state.rps_msg = "请选择：石头、剪刀、布"
        st.session_state.rps_pc = ""
        st.rerun()


# ---------------------- 游戏3：21点 ----------------------
def blackjack():
    def init_deck():
        ranks = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
        deck = []
        for _ in range(4):
            deck.extend(ranks)
        random.shuffle(deck)
        return deck

    def reset_bj():
        st.session_state.bj_deck = init_deck()
        st.session_state.bj_player = []
        st.session_state.bj_computer = []
        st.session_state.bj_p_sum = 0
        st.session_state.bj_c_sum = 0
        st.session_state.bj_over = False
        st.session_state.bj_msg = ""
        # 各发两张
        for _ in range(2):
            c = st.session_state.bj_deck.pop()
            st.session_state.bj_player.append(c)
            st.session_state.bj_p_sum += c
        for _ in range(2):
            c = st.session_state.bj_deck.pop()
            st.session_state.bj_computer.append(c)
            st.session_state.bj_c_sum += c
        if st.session_state.bj_p_sum > 21:
            st.session_state.bj_over = True
            st.session_state.bj_msg = "你爆牌了，输啦！"

    if "bj_deck" not in st.session_state:
        reset_bj()

    st.subheader("🃏 游戏3 · 21点")

    # 玩家手牌（上方）
    st.write("玩家手牌")
    p_html = "".join([f"<span class='card'>{x}</span>" for x in st.session_state.bj_player])
    st.markdown(p_html, unsafe_allow_html=True)
    st.write(f"玩家总和：{st.session_state.bj_p_sum}")

    # 电脑手牌（下方）
    st.write("电脑手牌")
    if st.session_state.bj_over:
        c_html = "".join([f"<span class='card'>{x}</span>" for x in st.session_state.bj_computer])
        st.markdown(c_html, unsafe_allow_html=True)
        st.write(f"电脑总和：{st.session_state.bj_c_sum}")
    else:
        c_html = f"<span class='card'>?</span>" + "".join(
            [f"<span class='card'>{x}</span>" for x in st.session_state.bj_computer[1:]]
        )
        st.markdown(c_html, unsafe_allow_html=True)
        st.write("电脑总和：???")

    if st.session_state.bj_msg:
        st.success(st.session_state.bj_msg)

    col1, col2, col3 = st.columns(3)
    with col1:
        hit = st.button("继续抽牌", disabled=st.session_state.bj_over)
    with col2:
        stand = st.button("停牌", disabled=st.session_state.bj_over)
    with col3:
        newbj = st.button("再来一局")

    if hit:
        c = st.session_state.bj_deck.pop()
        st.session_state.bj_player.append(c)
        st.session_state.bj_p_sum += c
        if st.session_state.bj_p_sum > 21:
            st.session_state.bj_over = True
            st.session_state.bj_msg = "你爆牌，输啦！"
        st.rerun()

    if stand:
        while st.session_state.bj_c_sum < 17 and st.session_state.bj_deck:
            c = st.session_state.bj_deck.pop()
            st.session_state.bj_computer.append(c)
            st.session_state.bj_c_sum += c
        st.session_state.bj_over = True
        p = st.session_state.bj_p_sum
        d = st.session_state.bj_c_sum
        if p > 21:
            res = "你爆牌，输啦！"
        elif d > 21:
            res = "电脑爆牌，你赢啦！"
        elif p > d:
            res = "你赢啦！"
        elif p < d:
            res = "你输啦！"
        else:
            res = "平局！"
        st.session_state.bj_msg = res
        st.rerun()

    if newbj:
        reset_bj()
        st.rerun()


# ---------------------- 主菜单（按你给的顺序） ----------------------
st.title("🎮 小游戏合集")
game_sel = st.selectbox(
    "选择游戏",
    ["游戏1：猜数字", "游戏2：石头剪刀布", "游戏3：21点"]
)

if game_sel == "游戏1：猜数字":
    guess_num()
elif game_sel == "游戏2：石头剪刀布":
    rps()
elif game_sel == "游戏3：21点":
    blackjack()
