
import streamlit as st
import json
from main import extract_job_details

st.set_page_config(
    page_title="Job Description Skill Extractor",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Job Description Skill Extractor")
st.caption("AI-powered extraction using Google Gemini")

st.divider()

st.subheader("Enter Job Description")

input_method = st.radio(
    "Choose input method:",
    ["Paste Text", "Upload TXT File"],
    horizontal=True
)

job_description = ""

if input_method == "Paste Text":
    job_description = st.text_area(
        "Paste the job description below",
        height=250,
        placeholder="Paste the complete job description here..."
    )

else:
    uploaded_file = st.file_uploader(
        "Upload a text file",
        type=["txt"]
    )

    if uploaded_file:
        job_description = uploaded_file.getvalue().decode("utf-8-sig")

if st.button("Extract Information", type="primary"):

    if not job_description.strip():
        st.warning("Please enter or upload a job description.")

    else:
        with st.spinner("Gemini AI is analyzing the job description..."):

            try:
                result = extract_job_details(job_description)

                st.success("Extraction completed successfully!")

                st.divider()
                st.subheader("Extracted Information")

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.markdown("### Skills")
                    if result["skills"]:
                        for skill in result["skills"]:
                            st.write("•", skill)
                    else:
                        st.write("No skills available")

                with col2:
                    st.markdown("### Experience")
                    st.write(result["experience"])

                with col3:
                    st.markdown("### Education")
                    st.write(result["education"])

                st.divider()

                st.subheader("JSON Output")
                st.json(result)

                json_data = json.dumps(result, indent=4)

                st.download_button(
                    "Download JSON",
                    data=json_data,
                    file_name="job_extracted_details.json",
                    mime="application/json"
                )

            except Exception as error:
                st.error(f"Extraction failed: {error}")

st.divider()
st.caption("Developed using Python, Streamlit and Google Gemini AI.")
