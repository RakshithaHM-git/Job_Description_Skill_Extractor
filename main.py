
import os
import json

from dotenv import load_dotenv
from pydantic import BaseModel, Field

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.runnables import RunnableParallel


# --------------------------------------------------
# 1. LOAD ENVIRONMENT VARIABLES
# --------------------------------------------------

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "Gemini API key not found. Check your .env file."
    )


# --------------------------------------------------
# 2. INITIALIZE GEMINI USING LANGCHAIN
# --------------------------------------------------

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=api_key,
    temperature=0
)


# --------------------------------------------------
# 3. DEFINE PYDANTIC OUTPUT SCHEMAS
# --------------------------------------------------

class SkillsResult(BaseModel):
    skills: list[str] = Field(
        description="Skills explicitly mentioned in the job description."
    )


class ExperienceResult(BaseModel):
    experience: str = Field(
        description="Required work experience or not_available."
    )


class EducationResult(BaseModel):
    education: str = Field(
        description="Required education or not_available."
    )


# --------------------------------------------------
# 4. CREATE OUTPUT PARSERS
# --------------------------------------------------

skills_parser = PydanticOutputParser(
    pydantic_object=SkillsResult
)

experience_parser = PydanticOutputParser(
    pydantic_object=ExperienceResult
)

education_parser = PydanticOutputParser(
    pydantic_object=EducationResult
)


# --------------------------------------------------
# 5. CREATE EXTRACTION PROMPTS
# --------------------------------------------------

skills_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are a job description skills extractor.

Extract only explicitly mentioned technical and
professional skills.

Do not infer or invent skills.
Return an empty list if no skills are mentioned.

{format_instructions}"""
    ),
    ("human", "Job Description:\n{job_description}")
]).partial(
    format_instructions=skills_parser.get_format_instructions()
)


experience_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are a job description experience extractor.

Extract the required work experience exactly as stated.

Do not confuse job duration with required experience.
Do not invent missing information.

If experience is not mentioned, return:
not_available

{format_instructions}"""
    ),
    ("human", "Job Description:\n{job_description}")
]).partial(
    format_instructions=experience_parser.get_format_instructions()
)


education_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are a job description education extractor.

Extract the explicitly mentioned educational
qualification.

Do not assume or invent qualifications.

If education is not mentioned, return:
not_available

{format_instructions}"""
    ),
    ("human", "Job Description:\n{job_description}")
]).partial(
    format_instructions=education_parser.get_format_instructions()
)


# --------------------------------------------------
# 6. BUILD INDIVIDUAL EXTRACTION CHAINS
# --------------------------------------------------

skills_chain = (
    skills_prompt
    | llm
    | skills_parser
)

experience_chain = (
    experience_prompt
    | llm
    | experience_parser
)

education_chain = (
    education_prompt
    | llm
    | education_parser
)


# --------------------------------------------------
# 7. EXECUTE CHAINS IN PARALLEL
# --------------------------------------------------

extraction_chain = RunnableParallel(
    skills=skills_chain,
    experience=experience_chain,
    education=education_chain
)


# --------------------------------------------------
# 8. MAIN EXTRACTION FUNCTION
# --------------------------------------------------

def extract_job_details(job_description):

    if not isinstance(job_description, str) or not job_description.strip():
        raise ValueError("Please provide a valid job description.")

    result = extraction_chain.invoke({
        "job_description": job_description.strip()
    })

    final_result = {
        "skills": result["skills"].skills,
        "experience": result["experience"].experience.strip(),
        "education": result["education"].education.strip()
    }

    # Validate missing values
    if not final_result["experience"]:
        final_result["experience"] = "not_available"

    if not final_result["education"]:
        final_result["education"] = "not_available"

    return final_result


# --------------------------------------------------
# 9. COMMAND LINE EXECUTION
# --------------------------------------------------

if __name__ == "__main__":

    print("\nJOB DESCRIPTION SKILL EXTRACTOR")
    print("-" * 40)

    job_description = input(
        "\nEnter Job Description: "
    )

    if not job_description.strip():

        print("\nPlease enter a valid job description.")

    else:

        try:

            print("\nProcessing job description...")

            result = extract_job_details(job_description)

            print("\nExtracted Information:")
            print(json.dumps(result, indent=4))

        except Exception as error:

            print("\nError:", error)
