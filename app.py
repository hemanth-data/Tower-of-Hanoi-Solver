"""
Tower of Hanoi Solver
An interactive Streamlit app that generates and visualizes an optimal Tower of Hanoi solution.
Users can choose the number of disks, inspect each move, and explore the recursive solution.
"""
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Tower of Hanoi Solver", page_icon="🗼", layout="wide")

def solve_hanoi(n, source="A", auxiliary="B", destination="C"):
    """Return the optimal sequence of moves using the recursive algorithm."""
    moves = []

    def move_disks(count, start, helper, end):
        if count == 0:
            return
        move_disks(count - 1, start, end, helper)
        moves.append((start, end))
        move_disks(count - 1, helper, start, end)

    move_disks(n, source, auxiliary, destination)
    return moves

def build_states(n, moves):
    """Build the peg contents after every move. Peg lists are bottom-to-top."""
    pegs = {"A": list(range(n, 0, -1)), "B": [], "C": []}
    states = [{peg: disks.copy() for peg, disks in pegs.items()}]
    for start, end in moves:
        disk = pegs[start].pop()
        pegs[end].append(disk)
        states.append({peg: disks.copy() for peg, disks in pegs.items()})
    return states

def draw_towers(state, n):
    """Render a simple disk-and-peg view with Streamlit columns."""
    cols = st.columns(3)
    peg_names = ["A", "B", "C"]
    palette = ["#7c3aed", "#2563eb", "#0891b2", "#059669", "#d97706",
               "#db2777", "#4f46e5", "#0d9488", "#9333ea", "#ea580c"]
    for col, peg in zip(cols, peg_names):
        with col:
            st.markdown(f"### Peg {peg}")
            disks = state[peg]
            # Display from largest at the bottom to smallest at the top.
            for disk in reversed(disks):
                width = 22 + disk * (68 / max(n, 1))
                color = palette[(disk - 1) % len(palette)]
                st.markdown(
                    f'<div style="height:25px;width:{width:.0f}%;max-width:230px;'
                    f'min-width:45px;margin:4px auto;background:{color};'
                    f'border-radius:8px;border:1px solid rgba(0,0,0,.15);'
                    f'text-align:center;color:white;font-weight:700;font-size:13px;'
                    f'line-height:25px">{disk}</div>',
                    unsafe_allow_html=True
                )
            st.markdown(
                '<div style="height:7px;background:#64748b;border-radius:5px;'
                'margin:8px auto 0;max-width:250px"></div>',
                unsafe_allow_html=True
            )
            st.caption(f"{len(disks)} disk(s)")

st.title("🗼 Tower of Hanoi Solver")
st.write("Explore the classic puzzle and watch the recursive algorithm solve it in the minimum number of moves.")

with st.sidebar:
    st.header("Puzzle settings")
    disk_count = st.slider("Number of disks", min_value=1, max_value=8, value=3)
    st.caption("The number of required moves grows as 2ⁿ − 1.")
    st.divider()
    st.markdown("**Rules**")
    st.markdown("- Move one disk at a time.\n- Only the top disk can be moved.\n- Never place a larger disk on a smaller disk.")

moves = solve_hanoi(disk_count)
states = build_states(disk_count, moves)
total_moves = len(moves)

metric1, metric2, metric3 = st.columns(3)
metric1.metric("Disks", disk_count)
metric2.metric("Minimum moves", total_moves)
metric3.metric("Algorithm", "Recursive")

st.subheader("Solution visualizer")
move_index = st.slider(
    "Select a step (0 = starting position)",
    min_value=0, max_value=total_moves, value=0,
    help="Move the slider to inspect the puzzle after each move."
)
current_state = states[move_index]

if move_index == 0:
    st.info("Starting position: all disks are on Peg A.")
else:
    start, end = moves[move_index - 1]
    st.success(f"Move {move_index}: move the top disk from Peg {start} to Peg {end}.")

draw_towers(current_state, disk_count)

left, middle, right = st.columns([1, 1, 1])
with left:
    if st.button("⏮ First step", use_container_width=True):
        st.session_state["step"] = 0
        st.rerun()
with middle:
    if st.button("↶ Previous move", use_container_width=True):
        st.session_state["step"] = max(0, move_index - 1)
        st.rerun()
with right:
    if st.button("Next move ↷", use_container_width=True):
        st.session_state["step"] = min(total_moves, move_index + 1)
        st.rerun()

# Keep the slider synchronized with the navigation buttons.
if "step" in st.session_state and st.session_state["step"] != move_index:
    st.session_state.pop("step", None)
    st.rerun()

st.subheader("Move list")
move_rows = [
    {"Move": i + 1, "From": start, "To": end}
    for i, (start, end) in enumerate(moves)
]
move_df = pd.DataFrame(move_rows)
if move_index > 0:
    st.dataframe(move_df.head(move_index), use_container_width=True, hide_index=True)
else:
    st.caption("No moves have been made yet. The move list will appear here as you advance.")

with st.expander("How the recursive algorithm works"):
    st.markdown(
        """
        1. Move the top **n − 1** disks from the source peg to the helper peg.
        2. Move the largest disk from the source peg to the destination peg.
        3. Move the **n − 1** disks from the helper peg to the destination peg.

        The process repeats until only one disk remains. The minimum number of moves is
        **2ⁿ − 1**. For example, 3 disks require 7 moves.
        """
    )

st.download_button(
    "Download complete move sequence (CSV)",
    data=move_df.to_csv(index=False).encode("utf-8"),
    file_name=f"tower_of_hanoi_{disk_count}_disks.csv",
    mime="text/csv",
    use_container_width=True
)

if move_index == total_moves:
    st.balloons()
    st.success("Puzzle solved! All disks are now on Peg C.")
