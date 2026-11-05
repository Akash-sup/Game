import streamlit as st

if "count" not in st.session_state:
    st.session_state.count = 0


def increment():
    st.session_state.count += 1


def decrement():
    st.session_state.count -= 1


def reset():
    st.session_state.count = 0


st.title("Counter")
st.write("Saved count (session_state):", st.session_state.count)

col1, col2, col3 = st.columns(3)
col1.button("-1", on_click=decrement)
col2.button("Reset", on_click=reset)
col3.button("+1", on_click=increment)

st.divider()

normal_count = 0
if st.button("Normal variable +1"):
    normal_count += 1
st.write("Normal variable:", normal_count)