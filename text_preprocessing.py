import re
import string
from typing import List, Dict, Optional
import pandas as pd

class ResumeTextProcessor:
    """
    Utility class for preprocessing and cleaning resume and job description texts.
    """
    
    def __init__(self):
        self.skill_patterns = {
            'programming_languages': [
                'python', 'java', 'javascript', 'c++', 'c#', 'r', 'scala', 'go', 'rust',
                'php', 'ruby', 'swift', 'kotlin', 'typescript', 'matlab', 'sas'
            ],
            'frameworks': [
                'django', 'flask', 'react', 'angular', 'vue', 'node.js', 'express',
                'spring', 'tensorflow', 'pytorch', 'keras', 'scikit-learn', 'pandas',
                'numpy', 'matplotlib', 'seaborn', 'plotly'
            ],
            'databases': [
                'sql', 'mysql', 'postgresql', 'mongodb', 'redis', 'cassandra',
                'oracle', 'sqlite', 'neo4j', 'elasticsearch'
            ],
            'cloud_platforms': [
                'aws', 'azure', 'gcp', 'google cloud', 'docker', 'kubernetes',
                'jenkins', 'gitlab', 'github actions', 'terraform'
            ],
            'tools': [
                'git', 'jira', 'confluence', 'tableau', 'power bi', 'excel',
                'jupyter', 'visual studio', 'intellij', 'eclipse'
            ]
        }
    
    def clean_text(self, text: str) -> str:
        """
        Clean and normalize text by removing unnecessary characters and formatting.
        
        Args:
            text: Raw text to clean
            
        Returns:
            Cleaned text
        """
        if not text or not isinstance(text, str):
            return ""
        
        # Remove URLs
        text = re.sub(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', '', text)
        
        # Remove email addresses
        text = re.sub(r'\S+@\S+', '', text)
        
        # Remove phone numbers
        text = re.sub(r'[\+]?[1-9]?[0-9]{3}-?[0-9]{3}-?[0-9]{4}', '', text)
        
        # Remove extra whitespace and newlines
        text = re.sub(r'\s+', ' ', text)
        
        # Remove leading/trailing whitespace
        text = text.strip()
        
        return text
    
    def extract_contact_info(self, resume_text: str) -> Dict[str, Optional[str]]:
        """
        Extract contact information from resume text.
        
        Args:
            resume_text: Resume text to parse
            
        Returns:
            Dictionary with extracted contact information
        """
        contact_info = {
            'email': None,
            'phone': None,
            'linkedin': None,
            'github': None
        }
        
        # Extract email
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        email_match = re.search(email_pattern, resume_text)
        if email_match:
            contact_info['email'] = email_match.group()
        
        # Extract phone
        phone_pattern = r'[\+]?[1-9]?[0-9]{3}[-.\s]?[0-9]{3}[-.\s]?[0-9]{4}'
        phone_match = re.search(phone_pattern, resume_text)
        if phone_match:
            contact_info['phone'] = phone_match.group()
        
        # Extract LinkedIn
        linkedin_pattern = r'linkedin\.com/in/[\w-]+'
        linkedin_match = re.search(linkedin_pattern, resume_text, re.IGNORECASE)
        if linkedin_match:
            contact_info['linkedin'] = linkedin_match.group()
        
        # Extract GitHub
        github_pattern = r'github\.com/[\w-]+'
        github_match = re.search(github_pattern, resume_text, re.IGNORECASE)
        if github_match:
            contact_info['github'] = github_match.group()
        
        return contact_info
    
    def extract_skills_by_category(self, text: str) -> Dict[str, List[str]]:
        """
        Extract skills from text categorized by type.
        
        Args:
            text: Text to extract skills from
            
        Returns:
            Dictionary with categorized skills
        """
        text_lower = text.lower()
        extracted_skills = {}
        
        for category, skills in self.skill_patterns.items():
            found_skills = []
            for skill in skills:
                if skill.lower() in text_lower:
                    found_skills.append(skill)
            extracted_skills[category] = found_skills
        
        return extracted_skills
    
    def extract_experience_years(self, resume_text: str) -> Optional[int]:
        """
        Extract years of experience from resume text.
        
        Args:
            resume_text: Resume text to parse
            
        Returns:
            Estimated years of experience or None
        """
        # Look for patterns like "5 years of experience", "3+ years", etc.
        experience_patterns = [
            r'(\d+)\+?\s*years?\s*(?:of\s*)?experience',
            r'(\d+)\+?\s*years?\s*(?:in|with)',
            r'experience[:\s]*(\d+)\+?\s*years?'
        ]
        
        for pattern in experience_patterns:
            matches = re.findall(pattern, resume_text.lower())
            if matches:
                return max([int(match) for match in matches])
        
        return None
    
    def extract_education_level(self, resume_text: str) -> List[str]:
        """
        Extract education level from resume text.
        
        Args:
            resume_text: Resume text to parse
            
        Returns:
            List of education levels found
        """
        education_keywords = [
            'phd', 'ph.d', 'doctorate', 'doctoral',
            'master', 'masters', 'mba', 'ms', 'm.s', 'ma', 'm.a',
            'bachelor', 'bachelors', 'bs', 'b.s', 'ba', 'b.a', 'be', 'b.e',
            'associate', 'diploma', 'certificate'
        ]
        
        text_lower = resume_text.lower()
        found_education = []
        
        for edu in education_keywords:
            if edu in text_lower:
                found_education.append(edu)
        
        return list(set(found_education))  # Remove duplicates
    
    def standardize_job_titles(self, title: str) -> str:
        """
        Standardize job titles for better matching.
        
        Args:
            title: Job title to standardize
            
        Returns:
            Standardized job title
        """
        title = title.lower().strip()
        
        # Common standardizations
        standardizations = {
            'data scientist': ['data scientist', 'data science', 'ds'],
            'software engineer': ['software engineer', 'software developer', 'developer', 'swe'],
            'machine learning engineer': ['ml engineer', 'machine learning engineer', 'mle'],
            'data analyst': ['data analyst', 'business analyst', 'data analytics'],
            'product manager': ['product manager', 'pm', 'product management'],
            'data engineer': ['data engineer', 'data engineering'],
            'devops engineer': ['devops', 'devops engineer', 'site reliability engineer', 'sre'],
            'frontend developer': ['frontend', 'front-end', 'ui developer'],
            'backend developer': ['backend', 'back-end', 'server developer'],
            'full stack developer': ['full stack', 'fullstack', 'full-stack']
        }
        
        for standard_title, variations in standardizations.items():
            if any(var in title for var in variations):
                return standard_title
        
        return title
    
    def parse_resume_sections(self, resume_text: str) -> Dict[str, str]:
        """
        Parse resume into different sections.
        
        Args:
            resume_text: Resume text to parse
            
        Returns:
            Dictionary with different resume sections
        """
        sections = {
            'summary': '',
            'experience': '',
            'education': '',
            'skills': '',
            'projects': ''
        }
        
        # Common section headers
        section_patterns = {
            'summary': r'(?:summary|profile|objective|about).*?(?=(?:experience|education|skills|projects|\Z))',
            'experience': r'(?:experience|work|employment|career).*?(?=(?:education|skills|projects|\Z))',
            'education': r'(?:education|academic|qualification).*?(?=(?:experience|skills|projects|\Z))',
            'skills': r'(?:skills|technical|competencies|technologies).*?(?=(?:experience|education|projects|\Z))',
            'projects': r'(?:projects|portfolio|achievements).*?(?=(?:experience|education|skills|\Z))'
        }
        
        text_lower = resume_text.lower()
        
        for section, pattern in section_patterns.items():
            match = re.search(pattern, text_lower, re.DOTALL | re.IGNORECASE)
            if match:
                sections[section] = match.group().strip()
        
        return sections

def load_sample_data() -> Dict[str, List[str]]:
    """
    Load sample resume and job description data for testing.
    
    Returns:
        Dictionary with sample resumes and job descriptions
    """
    sample_resumes = [
        """
        John Doe
        Data Scientist
        john.doe@email.com | (555) 123-4567 | linkedin.com/in/johndoe
        
        SUMMARY
        Experienced Data Scientist with 5+ years in machine learning, statistical analysis, 
        and data visualization. Proficient in Python, R, SQL, and various ML frameworks.
        
        EXPERIENCE
        Senior Data Scientist - Tech Corp (2020-Present)
        - Developed machine learning models using Python, scikit-learn, and TensorFlow
        - Built predictive analytics solutions increasing revenue by 15%
        - Led team of 3 junior data scientists
        
        Data Analyst - Analytics Inc (2018-2020)
        - Performed statistical analysis using R and SQL
        - Created dashboards using Tableau and Power BI
        
        EDUCATION
        Master of Science in Data Science - University XYZ (2018)
        Bachelor of Science in Statistics - College ABC (2016)
        
        SKILLS
        Programming: Python, R, SQL, JavaScript
        ML/AI: scikit-learn, TensorFlow, PyTorch, Keras
        Visualization: Tableau, Power BI, matplotlib, seaborn
        Cloud: AWS, Azure
        """,
        
        """
        Jane Smith
        Software Engineer
        jane.smith@email.com | (555) 987-6543
        
        SUMMARY
        Full-stack software engineer with 4 years of experience building scalable web applications.
        Expert in JavaScript, React, Node.js, and cloud technologies.
        
        EXPERIENCE
        Software Engineer - StartupXYZ (2021-Present)
        - Developed React-based frontend applications
        - Built REST APIs using Node.js and Express
        - Deployed applications on AWS using Docker
        
        Junior Developer - WebCorp (2020-2021)
        - Maintained legacy PHP applications
        - Learned modern JavaScript frameworks
        
        EDUCATION
        Bachelor of Computer Science - Tech University (2020)
        
        SKILLS
        Frontend: React, Angular, HTML, CSS, JavaScript
        Backend: Node.js, Express, Python, Django
        Database: MongoDB, PostgreSQL, MySQL
        Cloud: AWS, Docker, Kubernetes
        """,
        
        """
        Mike Johnson
        Machine Learning Engineer
        mike.j@email.com | github.com/mikej
        
        SUMMARY
        ML Engineer with 6 years focusing on deep learning and computer vision.
        PhD in Computer Science with expertise in neural networks and AI research.
        
        EXPERIENCE
        Senior ML Engineer - AI Company (2019-Present)
        - Developed computer vision models using PyTorch and OpenCV
        - Implemented MLOps pipelines using Kubernetes and MLflow
        - Published 5 research papers in top-tier conferences
        
        Research Scientist - University Lab (2017-2019)
        - Conducted research in deep learning and computer vision
        - Supervised graduate students and research projects
        
        EDUCATION
        PhD in Computer Science - Research University (2017)
        Master of Science in AI - Tech Institute (2014)
        
        SKILLS
        ML/AI: PyTorch, TensorFlow, OpenCV, scikit-learn
        Programming: Python, C++, CUDA
        MLOps: Docker, Kubernetes, MLflow, Airflow
        Research: Computer Vision, Deep Learning, NLP
        """
    ]
    
    sample_job_descriptions = [
        """
        Senior Data Scientist Position
        
        We are seeking a highly skilled Senior Data Scientist to join our analytics team.
        
        REQUIREMENTS:
        - Master's degree in Data Science, Statistics, or related field
        - 5+ years of experience in data science and machine learning
        - Strong proficiency in Python and R
        - Experience with machine learning frameworks (scikit-learn, TensorFlow, PyTorch)
        - Knowledge of SQL and database management
        - Experience with data visualization tools (Tableau, Power BI)
        - Strong statistical analysis and modeling skills
        - Experience with cloud platforms (AWS, Azure)
        - Leadership experience preferred
        
        RESPONSIBILITIES:
        - Develop and deploy machine learning models
        - Perform statistical analysis and hypothesis testing
        - Create data visualizations and reports
        - Lead junior team members
        - Collaborate with cross-functional teams
        """,
        
        """
        Machine Learning Engineer - Computer Vision
        
        Join our AI team to develop cutting-edge computer vision solutions.
        
        REQUIREMENTS:
        - PhD or Master's in Computer Science, AI, or related field
        - 4+ years of experience in machine learning and computer vision
        - Expert-level Python programming skills
        - Deep experience with PyTorch or TensorFlow
        - Knowledge of computer vision libraries (OpenCV, PIL)
        - Experience with MLOps and model deployment
        - Familiarity with Docker and Kubernetes
        - Research background preferred
        - Experience with CUDA and GPU programming a plus
        
        RESPONSIBILITIES:
        - Design and implement computer vision algorithms
        - Develop and maintain ML pipelines
        - Deploy models to production environments
        - Collaborate with research teams
        - Stay current with latest AI research
        """
    ]
    
    return {
        'resumes': sample_resumes,
        'job_descriptions': sample_job_descriptions
    }