import re
import json

print("JOB DESCRIPTION SKILL EXTRACTOR")

job_description = input("Enter Job Description: ")

# Extract skills
known_skills = [
    "Python", "Java", "C++", "JavaScript",
    "SQL", "HTML", "CSS", "React",
    "Machine Learning", "Deep Learning"
]

skills = []

for skill in known_skills:
    pattern = r"\b" + re.escape(skill) + r"\b"

    if re.search(pattern, job_description, re.IGNORECASE):
        skills.append(skill)

# Extract experience
experience_match = re.search(
    r"\b\d+\s*(?:years?|months?)"
    r"(?:\s+of)?(?:\s+experience)?\b",
    job_description,
    re.IGNORECASE
)

experience = (
    experience_match.group()
    if experience_match
    else "not_available"
)

# Extract education
education_match = re.search(
    r"\b(?:Bachelor'?s|Master'?s)\s+degree"
    r"(?:\s+in\s+[A-Za-z ]+)?",
    job_description,
    re.IGNORECASE
)

education = (
    education_match.group()
    if education_match
    else "not_available"
)

# Create JSON output
result = {
    "skills": skills,
    "experience": experience,
    "education": education
}

print("\nExtracted Information:")
print(json.dumps(result, indent=4))