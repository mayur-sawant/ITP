import streamlit as st

from web_loader import analyze_url


st.set_page_config(page_title="Web Page Analyzer")
st.title("Web Page Analyzer")
st.write("Enter a web page URL to load and analyze its content.")

with st.form("url_analysis_form"):
    url = st.text_input("Web page URL", placeholder="https://example.com")
    submitted = st.form_submit_button("Analyze page", type="primary")

if submitted:
    try:
        with st.spinner("Loading and analyzing the web page..."):
            analysis = analyze_url(url)
    except ValueError as error:
        st.error(str(error))
    else:
        st.subheader("Analysis")
        st.markdown(analysis)
