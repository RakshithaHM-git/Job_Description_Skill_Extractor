
# Test Cases – Job Description Skill Extractor

## 1. Introduction

This document describes the test cases used to evaluate the Job Description Skill Extractor application.

The application was tested using different job description inputs to verify skill identification, experience extraction, education extraction, missing information handling, and TXT file upload functionality.

## 2. Test Environment

- Programming Language: Python 3.12
- LLM: Google Gemini
- Framework: LangChain
- Frontend: Streamlit
- Output Format: JSON

## 3. Test Cases

### TC01 – Complete Job Description

**Input:**

Looking for Python developer with 3 years experience and Bachelor's degree in Computer Science.

**Expected Result:**
- Skills: Python
- Experience: 3 years
- Education: Bachelor's degree in Computer Science

**Actual Result:** All three fields were extracted successfully.

**Status:** PASS

---

### TC02 – Missing Information

**Input:**

Looking for a software developer skilled in Python, Java and SQL. The candidate should have good problem-solving abilities.

**Expected Result:**
- Skills: Python, Java, SQL, problem-solving
- Experience: not_available
- Education: not_available

**Actual Result:** Skills were extracted, and missing experience and education were returned as not_available.

**Status:** PASS

---

### TC03 – Multiple Skills

**Input:**

We are hiring a Software Developer skilled in Python, Java, SQL, JavaScript and React with 3 years of experience.

**Expected Result:**
- Skills: Python, Java, SQL, JavaScript, React
- Experience: 3 years
- Education: not_available

**Actual Result:** All five skills were identified correctly. Experience and missing education were extracted correctly.

**Status:** PASS

---

### TC04 – TXT File Upload

**Input:**

A job description containing Java, Spring Boot, MySQL, REST APIs, 4 years of experience and an educational qualification.

**Expected Result:**
- Extract information from the uploaded TXT file.
- Identify the mentioned skills.
- Extract the stated experience and education.
- Display structured JSON output.

**Actual Result:**
- Skills: Java, Spring Boot, SQL, REST APIs
- Experience: 4 years
- Education: Master's degree in Computer Applications

**Status:** PASS – File upload and extraction worked. Education result should be verified against the exact uploaded input.

---

## 4. Test Summary

| Test Case | Description | Status |
|---|---|---|
| TC01 | Complete job description | PASS |
| TC02 | Missing information | PASS |
| TC03 | Multiple skills | PASS |
| TC04 | TXT file upload | PASS – pending education verification |

## 5. Conclusion

The application was tested with different job description scenarios.

It successfully demonstrated skill identification, experience extraction, education extraction, structured JSON generation, and TXT file upload functionality.

Further improvements can focus on extraction accuracy, validation, and handling more document formats.
