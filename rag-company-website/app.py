import streamlit as st
from backend import get_response

st.title("🏢 AI Company Assistant")

role = st.selectbox("Select Role", ["employee", "admin"])
query = st.text_input("Ask your question")

if st.button("Submit"):
    response = get_response(query, role)
    st.write(response)