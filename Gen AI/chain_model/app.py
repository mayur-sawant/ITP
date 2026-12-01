import streamlit as st

from bot import generate_content


st.set_page_config(page_title="Topic Study Assistant", page_icon="📚")
st.title("Topic Study Assistant")
st.write("Enter a topic to generate a summary, keywords, and interview questions.")

with st.form("topic_form"):
    topic = st.text_input("Topic", placeholder="For example, renewable energy")
    submitted = st.form_submit_button("Generate", type="primary")

if submitted:
    if not topic.strip():
        st.warning("Enter a topic to continue.")
    else:
        try:
            with st.spinner("Generating results..."):
                result = generate_content(topic)

            st.subheader(f"Results: {topic.strip()}")
            st.markdown("### Summary")
            st.write(result["summary"])
            st.markdown("### Keywords")
            st.write(result["keywords"])
            st.markdown("### Interview questions")
            st.write(result["questions"])
        except (RuntimeError, ValueError) as exc:
            st.error(f"Could not generate results: {exc}")
