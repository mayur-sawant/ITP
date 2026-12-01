import streamlit as st



st.title("My Streamlit App")
st.write("Welcome to my app!")  
st.markdown('<p style="color: lime; font-size: 18px;">This is a simple Streamlit application.</p>', unsafe_allow_html=True)
st.warning("This is a warning message.")
st.divider()
st.text_area("Enter your text here:", height=100)
st.button("Submit")
st.checkbox("Check me out")
st.radio("Choose an option:", ["Option 1", "Option 2", "Option 3"]) 
st.selectbox("Select an option:", ["Option A", "Option B", "Option C"])
st.multiselect("Select multiple options:", ["Option X", "Option Y", "Option Z"])
st.slider("Select a value:", 0, 100, 50)
st.progress(70)
st.date_input("Select a date:")
st.time_input("Select a time:")
st.file_uploader("Upload a file:")
st.color_picker("Pick a color:")
st.metric("Temperature", "25°C", delta="1.5°C")