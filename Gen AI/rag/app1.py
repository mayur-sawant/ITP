import streamlit as st

from chunk_loader import analize_file



st.set_page_config(page_title="PDF File Analyzer")
st.title("PDF File Analyzer")
st.write("Upload a PDF file to analyze its content.")

with st.form("url_analysis_form"):
    file = st.file_uploader("Upload a PDF file", type=["pdf"])
    submitted = st.form_submit_button("Analyze page", type="primary")

if submitted:
    try:
        with st.spinner("Loading and analyzing the PDF file..."):
            analysis = analize_file(file )
    except ValueError as error:
        st.error(str(error))
    else:
        st.subheader("Analysis")
        st.markdown(analysis)
