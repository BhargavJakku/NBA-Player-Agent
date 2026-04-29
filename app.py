import streamlit as st 
from agent import fantasy_agent
from dotenv import load_dotenv

load_dotenv()


st.title("NBA Fantasy Agent 🏀")

st.set_page_config(
    page_title="NBA Fantasy Agent",
    page_icon="🏀",
    layout="centered"
)

st.write("Compare recent performance of NBA players to decide who to start in your fantasy lineup.")

query = st.text_input(
    "Compare players:",
    placeholder="LeBron James , Stephen Curry"
) 

refresh = st.checkbox("Refresh Data", value=False)

if st.button("Get Recommendation"):
    if query:
        with st.spinner("Analyzing player data..."):
            result = fantasy_agent(query, refresh)
            st.markdown(result)
    else:
        st.warning("Please enter player names to compare.")