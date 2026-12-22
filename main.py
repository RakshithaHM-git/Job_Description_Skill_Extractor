
import os
import json
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found. Check your .env file.")

# Connect to Gemini
client = genai.Client(api_key=api_key)


# Function to extract job details using AI
def extract_job_details(job_description):

    prompt = f"""
    You are an intelligent Job Description Information Extractor.

    Extract the following information from the given job description:

    1. Skills: Identify all technical and professional skills explicitly mentioned.
    2. Experience: Identify the required work experience.
    3. Education: Identify the required educational qualification.

    Rules:
    - Do not invent or assume missing information.
    - Return an empty list if skills are not mentioned.
    - Return "not_available" if experience is missing.
    - Return "not_available" if education is missing.
    - Extract only information present in the job description.

    Job Description:
    {job_description}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_schema": {
                "type": "OBJECT",
                "properties": {
                    "skills": {
                        "type": "ARRAY",
                        "items": {"type": "STRING"}
                    },
                    "experience": {
                        "type": "STRING"
                    },
                    "education": {
                        "type": "STRING"
                    }
                },
                "required": [
                    "skills",
                    "experience",
                    "education"
                ]
            }
        }
    )

    return json.loads(response.text)


# Main program
print("JOB DESCRIPTION SKILL EXTRACTOR")

job_description = input("Enter Job Description: ")

if not job_description.strip():
    print("Please enter a valid job description.")

else:
    try:
        result = extract_job_details(job_description)

        print("\nExtracted Information:")
        print(json.dumps(result, indent=4))

    except Exception as error:
        print("\nError:", error)
