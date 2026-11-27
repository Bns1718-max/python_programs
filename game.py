
import streamlit as st
import random

st.set_page_config(
    page_title="Water Sort Puzzle",
    page_icon="🧪",
    layout="centered"
)

# Game settings
CAPACITY = 4

COLORS = {
    "Red": "#ff4b4b",
    "Blue": "#4287f5",
    "Green": "#2ecc71",
    "Yellow": "#f1c40f",
    "Purple": "#9b59b6",
    "Orange": "#ff8c42",
}

# Initialize game
def new_game(level=3):
    color_names = list(COLORS.keys())[:level]
    water = []

    for color in color_names:
        water.extend([color] * CAPACITY)

    random.shuffle(water)

    bottles = []

    for i in range(level):
        bottles.append(water[i * CAPACITY:(i + 1) * CAPACITY])

    bottles.extend([[], []])

    st.session_state.bottles = bottles
    st.session_state.moves = 0
    st.session_state.selected = None
    st.session_state.history = []

# Check win
def check_win():
    for bottle in st.session_state.bottles:
        if len(bottle) == 0:
            continue
        if len(bottle) != CAPACITY:
            return False
        if len(set(bottle)) != 1:
            return False
    return True

# Pour water
def pour(source, target):

    bottles = st.session_state.bottles

    if source == target:
        return

    if not bottles[source]:
        return

    if len(bottles[target]) >= CAPACITY:
        return

    top_color = bottles[source][-1]

    if bottles[target] and bottles[target][-1] != top_color:
        return

    # Save previous state
    st.session_state.history.append(
        [b.copy() for b in bottles]
    )

    # Pour one continuous group of same-colored water
    count = 0
    for color in reversed(bottles[source]):
        if color == top_color:
            count += 1
        else:
            break

    available = CAPACITY - len(bottles[target])
    amount = min(count, available)

    for _ in range(amount):
        bottles[target].append(bottles[source].pop())

    st.session_state.moves += 1
    st.session_state.selected = None

# Start game
if "bottles" not in st.session_state:
    new_game()

st.title("🧪 Water Sort Puzzle")
st.caption("Sort the coloured water into separate bottles!")

st.divider()

# Sidebar
st.sidebar.title("🎮 Game Menu")

level = st.sidebar.selectbox(
    "Choose difficulty",
    ["Easy", "Medium", "Hard"]
)

levels = {
    "Easy": 3,
    "Medium": 4,
    "Hard": 6
}

if st.sidebar.button("🔄 New Game"):
    new_game(levels[level])
    st.rerun()

if st.sidebar.button("↩️ Undo"):
    if st.session_state.history:
        st.session_state.bottles = st.session_state.history.pop()
        st.session_state.moves -= 1
        st.session_state.selected = None
        st.rerun()

st.metric("Total Moves", st.session_state.moves)

st.info(
    "Select a bottle and then select another bottle "
    "to pour the water."
)

# Display bottles
bottles = st.session_state.bottles

columns = st.columns(4)

for i, bottle in enumerate(bottles):

    with columns[i % 4]:

        st.markdown(
            f"### Bottle {i + 1}",
            text_alignment="center"
        )

        # Display layers from top to bottom
        display = bottle[::-1]

        for j in range(CAPACITY):

            if j < len(display):
                color = COLORS[display[j]]

                st.markdown(
                    f"""
                    <div style="
                    height:35px;
                    background:{color};
                    border:2px solid white;
                    border-radius:6px;
                    margin:3px auto;
                    width:65px;
                    ">
                    </div>
                    """,
                    unsafe_allow_html=True
                )
            else:
                st.markdown(
                    """
                    <div style="
                    height:35px;
                    background:#e5e7eb;
                    border:2px dashed #94a3b8;
                    border-radius:6px;
                    margin:3px auto;
                    width:65px;
                    ">
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        if st.button(
            "Select",
            key=f"bottle_{i}",
            use_container_width=True
        ):

            selected = st.session_state.selected

            if selected is None:
                if bottle:
                    st.session_state.selected = i

            else:
                if selected == i:
                    st.session_state.selected = None
                else:
                    pour(selected, i)

            st.rerun()

# Win condition
if check_win():
    st.balloons()
    st.success(
        f"🎉 Congratulations! You solved the puzzle "
        f"in {st.session_state.moves} moves!"
    )

st.divider()

st.caption("Developed using Python and Streamlit.")
