import streamlit as st
import math

# セッション状態の初期化
if 'game_started' not in st.session_state:
    st.session_state.game_started = False
if 'players' not in st.session_state:
    st.session_state.players = []
if 'pot' not in st.session_state:
    st.session_state.pot = 0
if 'inputs' not in st.session_state:
    st.session_state.inputs = {}
if 'winners' not in st.session_state:
    st.session_state.winners = []

def main():
    st.title("スタック管理")

    if not st.session_state.game_started:
        # ゲーム設定画面
        st.header("ゲーム設定")
        
        num_players = st.selectbox("参加者人数", list(range(1, 11)), index=0)
        
        players = []
        all_filled = True
        for i in range(num_players):
            col1, col2 = st.columns(2)
            with col1:
                name = st.text_input(f"参加者{i+1} 名前", key=f"name_{i}")
            with col2:
                stack = st.number_input(f"参加者{i+1} 初期スタック", min_value=0, step=1, key=f"stack_{i}")
            if not name or stack is None:
                all_filled = False
            players.append({"name": name, "stack": stack})
        
        if all_filled and st.button("Game Start"):
            st.session_state.players = players
            st.session_state.game_started = True
            st.session_state.pot = 0
            st.session_state.inputs = {p["name"]: 0 for p in players}
            st.rerun()
    else:
        # ゲーム進行画面
        st.header("ゲーム進行")
        
        # 参加者表示
        cols = st.columns(len(st.session_state.players))
        for i, player in enumerate(st.session_state.players):
            with cols[i]:
                st.write(f"**{player['name']}**")
                st.write(f"スタック: {player['stack']}")
                input_val = st.number_input(
                    f"出す額 ({player['name']})",
                    min_value=0,
                    max_value=player['stack'],
                    value=st.session_state.inputs.get(player['name'], 0),
                    step=1,
                    key=f"input_{player['name']}"
                )
                st.session_state.inputs[player['name']] = input_val
                if input_val > player['stack']:
                    st.error("スタックを超えています")
        
        # Pot 表示
        st.subheader(f"Pot: {st.session_state.pot}")
        
        # Turn End ボタン
        if st.button("Turn End"):
            total_input = sum(st.session_state.inputs.values())
            st.session_state.pot += total_input
            for player in st.session_state.players:
                player['stack'] -= st.session_state.inputs[player['name']]
            st.session_state.inputs = {p["name"]: 0 for p in st.session_state.players}
            st.rerun()
        
        # Pot 配分
        if st.session_state.pot > 0:
            winners = st.multiselect("勝者を選択", [p["name"] for p in st.session_state.players], default=st.session_state.winners, key='winners')
            if st.button("配分実行") and winners:
                share = math.floor(st.session_state.pot / len(winners))
                for winner in winners:
                    for player in st.session_state.players:
                        if player["name"] == winner:
                            player["stack"] += share
                            break
                st.session_state.pot = 0
                st.rerun()

if __name__ == "__main__":
    main()