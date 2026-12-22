
# Job Description Skill Extractor

An AI-powered application that extracts skills, experience, and educational qualifications from job descriptions using Google Gemini AI.

## Project Overview

Job descriptions often contain important hiring requirements hidden in lengthy paragraphs. Manually identifying these details can be time-consuming.

This project uses a Large Language Model (LLM) to analyze job descriptions and convert relevant information into structured JSON output.

## Features

- Extracts technical and professional skills.
- Identifies required work experience.
- Extracts educational qualifications.
- Handles missing information without inventing details.
- Accepts pasted job description text.
- Supports TXT file uploads.
- Generates structured JSON output.
- Allows users to download extracted results as JSON.
- Provides an interactive web interface.

## Technologies Used

- Python
- Google Gemini AI
- Gemini API
- Streamlit
- JSON
- Python-dotenv

## Project Structure

    Job_Description_Skill_Extractor/
    |
    |-- main.py
    |-- app.py
    |-- .env
    |-- .gitignore
    |-- README.md

## Installation

1. Clone the repository:

   git clone https://github.com/RakshithaHM-git/Job_Description_Skill_Extractor.git

2. Navigate to the project directory:

   cd Job_Description_Skill_Extractor

3. Install dependencies:

   pip install google-genai python-dotenv streamlit

4. Create a `.env` file in the project directory.

5. Add your Gemini API key:

   GEMINI_API_KEY=your_api_key_here

## Run the Application

Start the Streamlit application:

    python -m streamlit run app.py

The application will open in your web browser.

## Sample Input

Looking for a Python developer with 2 years of experience.

Required skills: Python, SQL, React and JavaScript.

Bachelor's degree in Computer Science required.

## Sample Output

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
