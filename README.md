
# Job Description Skill Extractor

An AI-powered application that extracts skills, work experience, and educational qualifications from job descriptions using Google Gemini AI and LangChain.

## Project Overview

Job descriptions often contain important hiring requirements hidden in lengthy paragraphs. Manually identifying these details can be time-consuming.

This project uses a Large Language Model (LLM) to analyze job descriptions and convert relevant information into structured JSON output.

## Key Features

- Extracts technical and professional skills.
- Identifies required work experience.
- Extracts educational qualifications.
- Handles missing information using `not_available`.
- Accepts pasted job description text.
- Supports TXT file uploads.
- Generates structured JSON output.
- Allows users to download extracted results as JSON.
- Provides an interactive Streamlit interface.
- Uses parallel extraction chains for processing.

## Technologies Used

- Python
- Google Gemini AI
- LangChain
- LangChain Google GenAI
- ChatPromptTemplate
- PydanticOutputParser
- RunnableParallel
- Streamlit
- JSON
- Python-dotenv

## Project Structure

```text
Job_Description_Skill_Extractor/
│
├── main.py
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── .gitattributes
```

Note: The `.env` file must be created locally. It is excluded from GitHub because it contains the private API key.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/RakshithaHM-git/Job_Description_Skill_Extractor.git
```

### 2. Navigate to the project directory

```bash
cd Job_Description_Skill_Extractor
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Gemini API Key

Create a `.env` file in the project directory.

Add your API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Never share or upload your actual API key.

## Run the Application

Start the Streamlit application:

```bash
python -m streamlit run app.py
```

The application will open in your web browser.

## Sample Input

```text
Looking for a Python developer with 2 years of experience.

Required skills: Python, SQL, React and JavaScript.

Bachelor's degree in Computer Science required.
```

## Expected JSON Output

```json
{
    "skills": [
        "Python",
        "SQL",
        "React",
        "JavaScript"
    ],
    "experience": "2 years",
    "education": "Bachelor's degree in Computer Science"
}
```

## Implementation Workflow

1. Initialize Gemini using LangChain.
2. Create extraction prompts using ChatPromptTemplate.
3. Define structured output schemas using Pydantic.
4. Create individual extraction chains for skills, experience, and education.
5. Execute extraction chains in parallel using RunnableParallel.
6. Combine the results into structured JSON.
7. Display the extracted information through Streamlit.

## Test Cases

- Clear job description.
- Missing experience or education details.
- Multiple skills in a job description.
- TXT file upload.

## Future Enhancements

- Support PDF and DOCX job descriptions.
- Improve extraction accuracy and validation.
- Add skill categorization.
- Deploy the application online.

## Author

Developed as part of the LLM Application Engineer Internship.

## License

This project is intended for educational and internship purposes.
