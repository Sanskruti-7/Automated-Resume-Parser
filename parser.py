import pdfplumber
import docx
import re
import os

def normalize_heading(text):

    text = text.upper()

    text = text.replace(" ", "")

    text = text.replace(":", "")

    return text

def read_pdf(path):

    text = ""

    with pdfplumber.open(path) as pdf:

        for page in pdf.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text


def read_docx(path):

    doc = docx.Document(path)

    text = []

    for para in doc.paragraphs:
        text.append(para.text)

    return "\n".join(text)

def extract_skills_from_database(text):

    skill_database = [

        "Python",
        "Java",
        "C",
        "C++",
        "HTML",
        "CSS",
        "JavaScript",
        "SQLite",
        "MySQL",
        "PostgreSQL",
        "Flask",
        "Django",
        "DBMS",
        "OOP",
        "Git",
        "GitHub",
        "React",
        "Bootstrap",
        "AutoCAD",
        "MATLAB"

    ]

    found_skills = []

    text_lower = text.lower()

    for skill in skill_database:

        if skill.lower() in text_lower:

            found_skills.append(skill)

    return found_skills

def extract_education_patterns(text):

    education = []

    patterns = [

        "Secondary School",
        "SSC",
        "HSC",
        "Diploma",
        "Bachelor",
        "B.Tech",
        "B.E",
        "M.Tech",
        "MCA",
        "BCA"

    ]

    lines = text.split("\n")

    for line in lines:

        for pattern in patterns:

            if pattern.lower() in line.lower():

                education.append(line.strip())

                break

    return education

def extract_skills(text):

    lines = text.split("\n")

    skills = []

    capture = False

    skill_headers = [
        "SKILLS",
        "TECHNICALSKILLS",
        "CORESKILLS",
        "KEYSKILLS"
    ]

    stop_headers = [
        "EDUCATION",
        "EXPERIENCE",
        "PROJECTS",
        "LANGUAGE",
        "LANGUAGES",
        "REFERENCES",
        "CERTIFICATES",
        "CERTIFICATIONS"
    ]

    for line in lines:

        clean = normalize_heading(line)

        if not capture:

            if clean in skill_headers:

                capture = True

                continue

        else:

            if clean in stop_headers:

                break

            if line.strip():

                skills.append(line.strip())

    return skills

def extract_education(text):

    lines = text.split("\n")

    education = []

    capture = False

    education_headers = [
        "EDUCATION",
        "ACADEMICDETAILS",
        "ACADEMICQUALIFICATIONS",
        "QUALIFICATIONS"
    ]

    stop_headers = [
        "SKILLS",
        "EXPERIENCE",
        "PROJECTS",
        "LANGUAGE",
        "LANGUAGES",
        "REFERENCES",
        "CERTIFICATES",
        "CERTIFICATIONS"
    ]

    for line in lines:

        clean = normalize_heading(line)

        if not capture:

            if clean in education_headers:

                capture = True

                continue

        else:

            if clean in stop_headers:

                break

            if line.strip():

                education.append(line.strip())

    return education

def extract_resume_data(file_path):

    try:

        ext = os.path.splitext(file_path)[1].lower()

        if ext == ".pdf":

         text = read_pdf(file_path)

         print("\n========== RESUME TEXT ==========\n")
         print(text)
         print("\n=================================\n")

        elif ext == ".docx":

            text = read_docx(file_path)

        else:

            return {

                "name": "Unsupported File",
                "email": "",
                "phone": "",
                "skills": "",
                "education": "",
                "linkedin": "",
                "github": "",
                "score": 0

            }

    except Exception as e:

        return {

            "name": "Invalid File",
            "email": "",
            "phone": "",
            "skills": str(e),
            "education": "",
            "linkedin": "",
            "github": "",
            "score": 0

        }

    lines = text.split("\n")

    name = "Not Found"

    for line in lines[:5]:

        line = line.strip()

        if 2 <= len(line.split()) <= 4:

            name = line

            break

    emails = re.findall(

        r'[\w\.-]+@[\w\.-]+',

        text

    )

    phones = re.findall(

        r'\+?\d[\d -]{8,15}\d',

        text

    )

    linkedin = re.findall(

        r'https?://(?:www\.)?linkedin\.com/[^\s]+',

        text

    )

    github = re.findall(

        r'https?://(?:www\.)?github\.com/[^\s]+',

        text

    )

    skills = extract_skills(text)

    if not skills:

        skills = extract_skills_from_database(text)

    education = extract_education(text)

    if not education:

        education = extract_education_patterns(text)
    score = 0

    if emails:
        score += 20

    if phones:
        score += 20

    if skills:
        score += 20

    if education:
        score += 20

    if linkedin:
        score += 10

    if github:
        score += 10

    return {

        "name":
        name,

        "email":
        emails[0]
        if emails else "Not Found",

        "phone":
        phones[0]
        if phones else "Not Found",

        "skills":
        "<br>".join(skills)
        if skills else "Not Found",

        "education":
        "<br>".join(education)
        if education else "Not Found",

        "linkedin":
        linkedin[0]
        if linkedin else "Not Found",

        "github":
        github[0]
        if github else "Not Found",

        "score":
        score

    }