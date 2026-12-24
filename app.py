
import streamlit as st
import json
import html
from main import extract_job_details

st.set_page_config(
    page_title="Job Description Skill Extractor",
    page_icon="💼",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
    .stApp {
        background-color: #f5f7fb;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1150px;
    }

    .header {
        background: linear-gradient(120deg, #142d5e, #2563a6);
        padding: 30px 35px;
        border-radius: 14px;
        color: white;
        margin-bottom: 25px;
    }

    .header h1 {
        color: white;
        font-size: 30px;
        margin-bottom: 8px;
    }

    .header p {
        color: #e1eafa;
        font-size: 15px;
        margin-bottom: 0;
    }

    .section-title {
        font-size: 21px;
        font-weight: 700;
        color: #172b4d;
        margin: 15px 0;
    }

    .result-card {
        background: white;
        border: 1px solid #e5eaf2;
        border-radius: 12px;
        padding: 22px;
        min-height: 145px;
        box-shadow: 0 2px 8px rgba(20, 45, 94, 0.04);
    }

    .result-label {
        color: #64748b;
        font-size: 13px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-bottom: 12px;
    }

    .result-value {
        color: #172b4d;
        font-size: 17px;
        font-weight: 600;
        overflow-wrap: anywhere;
    }

    .skill-tag {
        display: inline-block;
        background: #eaf2ff;
        color: #2056a5;
        padding: 7px 12px;
        border-radius: 6px;
        margin: 4px 5px 4px 0;
        font-size: 13px;
        font-weight: 600;
    }

    div.stButton > button {
        background-color: #2459a6;
        color: white;
        border: none;
        border-radius: 8px;
        padding: 10px 25px;
        font-weight: 600;
        width: 100%;
    }

    div.stButton > button:hover {
        background-color: #173f7a;
        color: white;
        border: none;
    }

    .footer {
        text-align: center;
        color: #8492a6;
        font-size: 12px;
        padding-top: 35px;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("""
<div class="header">
    <h1>Job Description Skill Extractor</h1>
    <p>AI-powered extraction of skills, experience and educational qualifications
    from job descriptions.</p>
</div>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown("## About the Tool")
    st.write(
        "This application uses Generative AI to analyze job descriptions "
        "and identify important recruitment requirements."
    )

    st.divider()

    st.markdown("### Key Features")
    st.write("• Skill identification")
    st.write("• Experience extraction")
    st.write("• Education extraction")
    st.write("• Structured JSON output")

    st.divider()

    st.markdown("### Technology Stack")
    st.write("Python")
    st.write("Google Gemini API")
    st.write("Streamlit")
    st.write("JSON")

# ---------------- INPUT SECTION ----------------
st.markdown('<div class="section-title">Job Description Input</div>',
            unsafe_allow_html=True)

input_method = st.radio(
    "Choose input method",
    ["Paste Job Description", "Upload TXT File"],
    horizontal=True
)

job_description = ""

if input_method == "Paste Job Description":
    job_description = st.text_area(
        "Enter the job description below",
        height=230,
        placeholder="Example: We are looking for a Python developer with 2 years of experience. Required skills include Python, SQL, React and JavaScript. Bachelor's degree in Computer Science required."
    )

else:
    uploaded_file = st.file_uploader(
        "Upload a job description (.txt)",
        type=["txt"]
    )

    if uploaded_file is not None:
        try:
            job_description = uploaded_file.getvalue().decode("utf-8-sig")
            st.success("File uploaded successfully.")
            st.text_area(
                "Uploaded job description",
                value=job_description,
                height=200,
                disabled=True
            )
        except UnicodeDecodeError:
            st.error("Unable to read this file. Please upload a UTF-8 text file.")

# ---------------- ANALYZE BUTTON ----------------
if st.button("Analyze Job Description", use_container_width=True):

    if not job_description.strip():
        st.warning("Please enter or upload a job description.")

    else:
        with st.spinner("Analyzing job description..."):
            try:
                result = extract_job_details(job_description)

                st.session_state["extraction_result"] = result

                st.success("Job description analyzed successfully!")

            except Exception as error:
                st.error(f"An error occurred: {error}")

# ---------------- RESULTS SECTION ----------------
if "extraction_result" in st.session_state:

    result = st.session_state["extraction_result"]

    skills = result.get("skills", [])
    experience = result.get("experience", "not_available")
    education = result.get("education", "not_available")

    if not isinstance(skills, list):
        skills = []

    st.divider()

    st.markdown(
        '<div class="section-title">Extraction Results</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div class="result-card">
            <div class="result-label">Skills Identified</div>
            <div class="result-value">{len(skills)} Skills</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="result-card">
            <div class="result-label">Experience</div>
            <div class="result-value">{html.escape(str(experience))}</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="result-card">
            <div class="result-label">Education</div>
            <div class="result-value">{html.escape(str(education))}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### Extracted Skills")

    if skills:
        skill_html = "".join(
            f'<span class="skill-tag">{html.escape(str(skill))}</span>'
            for skill in skills
        )
        st.markdown(skill_html, unsafe_allow_html=True)
    else:
        st.info("No skills were mentioned in the job description.")

    st.markdown("### Structured JSON Output")
    st.json(result)

    json_data = json.dumps(result, indent=4)

    st.download_button(
        label="Download JSON Result",
        data=json_data,
        file_name="extracted_job_details.json",
        mime="application/json",
        use_container_width=True
    )

# ---------------- FOOTER ----------------
st.markdown("""
<div class="footer">
    Job Description Skill Extractor | Built using Python, Gemini AI and Streamlit
</div>
""", unsafe_allow_html=True)
