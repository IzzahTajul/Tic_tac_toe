import streamlit as st
import numpy as np

# --- PAGE CONFIG ---
st.set_page_config(page_title="💖 Nuh&Lydia Tic Tac Toe", layout="centered")

# --- STYLING ---
st.markdown("""
<style>
/* Background gradient */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #E538C6, #6A0DAD);
    color: white;
}

/* Sidebar optional */
[data-testid="stSidebar"] {
    background-color: rgba(255, 255, 255, 0.1);
}

/* Center title and give it glow */
h1 {
    text-align: center;
    font-family: 'Trebuchet MS', sans-serif;
    color: #fff;
    text-shadow: 0 0 15px #fff, 0 0 30px #E538C6;
}

/* Neon button styles */
div.stButton > button {
    background-color: transparent;
    color: white;
    border: 2px solid #fff;
    border-radius: 12px;
    padding: 15px 25px;
    font-size: 25px;
    font-weight: bold;
    transition: all 0.3s ease-in-out;
    box-shadow: 0 0 15px #ff9ff3, 0 0 30px #E538C6;
}

div.stButton > button:hover {
    background-color: #fff;
    color: #E538C6;
    transform: scale(1.05);
    box-shadow: 0 0 25px #fff, 0 0 40px #E538C6;
}

/* Winner message */
.winner {
    text-align: center;
    font-size: 30px;
    color: #00ffcc;
    text-shadow: 0 0 15px #00ffcc, 0 0 30px #E538C6;
    margin-top: 20px;
}
</style>
""", unsafe_allow_html=True)

# --- GAME LOGIC ---
def initialize_game():
    if 'board' not in st.session_state:
        st.session_state.board = np.full((3, 3), ' ', dtype=str)
    if 'current_player' not in st.session_state:
        st.session_state.current_player = 'X'
    if 'game_over' not in st.session_state:
        st.session_state.game_over = False
    if 'winner' not in st.session_state:
        st.session_state.winner = None
    
    # Initialize player names in session state
    if 'player_x_name' not in st.session_state:
        st.session_state.player_x_name = "Player X"
    if 'player_o_name' not in st.session_state:
        st.session_state.player_o_name = "Player O"


def reset_game():
    st.session_state.board = np.full((3, 3), ' ', dtype=str)
    st.session_state.current_player = 'X'
    st.session_state.game_over = False
    st.session_state.winner = None

def check_winner():
    b = st.session_state.board
    # Rows, columns, diagonals
    for i in range(3):
        if np.all(b[i, :] == b[i, 0]) and b[i, 0] != ' ':
            return b[i, 0]
        if np.all(b[:, i] == b[0, i]) and b[0, i] != ' ':
            return b[0, i]
    if np.all(np.diag(b) == b[0, 0]) and b[0, 0] != ' ':
        return b[0, 0]
    if np.all(np.diag(np.fliplr(b)) == b[0, 2]) and b[0, 2] != ' ':
        return b[0, 2]
    if ' ' not in b:
        return 'Draw'
    return None

def make_move(row, col):
    if not st.session_state.game_over and st.session_state.board[row, col] == ' ':
        st.session_state.board[row, col] = st.session_state.current_player
        winner = check_winner()
        if winner:
            st.session_state.winner = winner
            st.session_state.game_over = True
        else:
            st.session_state.current_player = 'O' if st.session_state.current_player == 'X' else 'X'

# --- MAIN ---
def main():
    initialize_game()
    st.title("💖 Nuh&Lydia Tic Tac Toe")

    # Name entry
    col1, col2 = st.columns(2)
    with col1:
        player_x_input = st.text_input("Player X Name:", value=st.session_state.player_x_name, placeholder="e.g. Izzah", key='input_x')
    with col2:
        player_o_input = st.text_input("Player O Name:", value=st.session_state.player_o_name, placeholder="e.g. Khairi", key='input_o')

    # Update session state names
    st.session_state.player_x_name = player_x_input
    st.session_state.player_o_name = player_o_input
    
    # Determine the name of the current player
    current_player_name = st.session_state.player_x_name if st.session_state.current_player == 'X' else st.session_state.player_o_name
    
    # Only show game board if both names are entered
    if st.session_state.player_x_name and st.session_state.player_o_name:
        st.markdown(f"### 👋 Welcome, **{st.session_state.player_x_name} (X)** and **{st.session_state.player_o_name} (O)!**")
        if not st.session_state.game_over:
            st.markdown(f"**Current Turn:** **{current_player_name}** ({st.session_state.current_player}) 🎮")

       # Display grid
        for i in range(3):
            cols = st.columns(3)
            for j in range(3):
                with cols[j]:
                    button_label = st.session_state.board[i, j] if st.session_state.board[i, j] != ' ' else ' '
                    
                    # ***Changed to use on_click with args***
                    st.button(
                        button_label, 
                        key=f"{i}-{j}",
                        on_click=make_move,
                        args=(i, j) # Pass row and column as arguments to the callback function
                    )

        # Show winner message
        if st.session_state.game_over:
            if st.session_state.winner == 'Draw':
                st.markdown('<p class="winner">It\'s a Draw! 🤝</p>', unsafe_allow_html=True)
            else:
                # Get the winner's name
                winner_name = st.session_state.player_x_name if st.session_state.winner == 'X' else st.session_state.player_o_name
                # ***Display player name in the winner message***
                st.markdown(f'<p class="winner">🏆**{winner_name}** {st.session_state.winner} wins!</p>', unsafe_allow_html=True)
                st.balloons() # 🎉 

            st.button("🔄 Play Again", on_click=reset_game)

    else:
        st.info("Please enter both player names to start the game.")

if __name__ == "__main__":
    main()

# -------SIGNATURE / FOOTER --------------------
st.markdown(
    '<p class="signature">Made with 🧠 by <b>IZZAHTAJUL😎</b> using Streamlit | 2025 💖 Nuh&Lydia Tic Tac Toe</p>',
    unsafe_allow_html=True
)
