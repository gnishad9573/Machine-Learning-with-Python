#!/usr/bin/env python3
"""
Simplified Resume Ranker Demo

This demonstration shows the core text processing capabilities
without requiring external ML dependencies.
"""

import re
from typing import List, Dict, Set
from collections import Counter

class SimpleResumeRanker:
    """
    Simplified version of resume ranker using basic text processing.
    """
    
    def __init__(self):
        self.stop_words = {
            'a', 'an', 'and', 'are', 'as', 'at', 'be', 'by', 'for', 'from',
            'has', 'he', 'in', 'is', 'it', 'its', 'of', 'on', 'that', 'the',
            'to', 'was', 'were', 'will', 'with', 'we', 'you', 'your', 'our',
            'have', 'had', 'been', 'this', 'these', 'they', 'them', 'their'
        }
        
        self.tech_skills = {
            'python', 'java', 'javascript', 'sql', 'react', 'angular', 'node.js',
            'machine learning', 'data science', 'tensorflow', 'pytorch', 'aws',
            'azure', 'docker', 'kubernetes', 'git', 'tableau', 'power bi'
        }
    
    def clean_text(self, text: str) -> str:
        """Clean and normalize text."""
        if not text:
            return ""
        
        # Convert to lowercase and remove special characters
        text = re.sub(r'[^a-zA-Z\s]', ' ', text.lower())
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text.strip())
        
        return text
    
    def extract_keywords(self, text: str) -> Set[str]:
        """Extract keywords from text."""
        cleaned = self.clean_text(text)
        words = cleaned.split()
        
        # Remove stop words and short words
        keywords = {
            word for word in words 
            if word not in self.stop_words and len(word) > 2
        }
        
        # Add technical skills found
        for skill in self.tech_skills:
            if skill.lower() in text.lower():
                keywords.add(skill)
        
        return keywords
    
    def calculate_keyword_overlap(self, resume: str, job_desc: str) -> float:
        """Calculate keyword overlap percentage."""
        job_keywords = self.extract_keywords(job_desc)
        resume_keywords = self.extract_keywords(resume)
        
        if not job_keywords:
            return 0.0
        
        overlap = len(job_keywords.intersection(resume_keywords))
        return overlap / len(job_keywords)
    
    def calculate_skill_match(self, resume: str, job_desc: str) -> float:
        """Calculate technical skill match."""
        resume_lower = resume.lower()
        job_lower = job_desc.lower()
        
        job_skills = {skill for skill in self.tech_skills if skill in job_lower}
        if not job_skills:
            return 0.0
        
        resume_skills = {skill for skill in job_skills if skill in resume_lower}
        return len(resume_skills) / len(job_skills)
    
    def rank_resumes(self, resumes: List[str], job_description: str) -> List[Dict]:
        """Rank resumes against job description."""
        results = []
        
        for i, resume in enumerate(resumes):
            keyword_score = self.calculate_keyword_overlap(resume, job_description)
            skill_score = self.calculate_skill_match(resume, job_description)
            
            # Simple composite score
            composite_score = (keyword_score * 0.6) + (skill_score * 0.4)
            
            results.append({
                'resume_id': f'Resume_{i+1}',
                'keyword_score': round(keyword_score, 3),
                'skill_score': round(skill_score, 3),
                'composite_score': round(composite_score, 3)
            })
        
        # Sort by composite score
        results.sort(key=lambda x: x['composite_score'], reverse=True)
        
        # Add ranks
        for rank, result in enumerate(results, 1):
            result['rank'] = rank
        
        return results

def demo_simple_ranking():
    """Demonstrate simple resume ranking."""
    print("🎯 Simple Resume Ranker Demo")
    print("=" * 50)
    
    # Sample data
    resumes = [
        """
        John Doe - Data Scientist
        john.doe@email.com
        
        SUMMARY
        Experienced Data Scientist with 5+ years in machine learning and Python.
        Expert in statistical analysis and data visualization.
        
        SKILLS
        - Python programming
        - Machine Learning (TensorFlow, scikit-learn)
        - SQL and database management
        - Data visualization with Tableau
        - AWS cloud services
        """,
        
        """
        Jane Smith - Software Engineer
        jane.smith@email.com
        
        SUMMARY
        Full-stack developer with 4 years experience in web applications.
        Specialized in JavaScript frameworks and cloud deployment.
        
        SKILLS
        - JavaScript, React, Angular
        - Node.js backend development
        - Docker and Kubernetes
        - AWS deployment
        - Git version control
        """,
        
        """
        Mike Johnson - ML Engineer
        mike.j@email.com
        
        SUMMARY
        Machine Learning Engineer with PhD in Computer Science.
        6 years experience in deep learning and computer vision.
        
        SKILLS
        - Python and C++ programming
        - PyTorch and TensorFlow
        - Computer vision and deep learning
        - Docker and Kubernetes for MLOps
        - Research and publications
        """
    ]
    
    job_description = """
    Senior Data Scientist Position
    
    We are seeking a Senior Data Scientist with expertise in:
    - Python programming and machine learning
    - Statistical analysis and data modeling
    - Experience with TensorFlow or PyTorch
    - SQL and database knowledge
    - Data visualization tools like Tableau
    - Cloud platforms (AWS preferred)
    - Leadership and team collaboration
    """
    
    # Initialize ranker
    ranker = SimpleResumeRanker()
    
    # Show job keywords
    job_keywords = ranker.extract_keywords(job_description)
    print(f"📋 Job Keywords: {', '.join(sorted(job_keywords)[:15])}...")
    
    # Rank resumes
    print(f"\n🔍 Ranking {len(resumes)} resumes...")
    results = ranker.rank_resumes(resumes, job_description)
    
    print(f"\n📊 Ranking Results:")
    print("-" * 80)
    print(f"{'Rank':<4} {'Resume':<10} {'Composite':<10} {'Keywords':<10} {'Skills':<10}")
    print("-" * 80)
    
    for result in results:
        print(f"{result['rank']:<4} {result['resume_id']:<10} "
              f"{result['composite_score']:<10} {result['keyword_score']:<10} "
              f"{result['skill_score']:<10}")
    
    # Detailed analysis
    print(f"\n📋 Detailed Analysis:")
    for result in results:
        resume_idx = int(result['resume_id'].split('_')[1]) - 1
        resume = resumes[resume_idx]
        
        # Extract candidate name
        first_line = resume.strip().split('\n')[0]
        name = first_line.split('-')[0].strip() if '-' in first_line else "Candidate"
        
        resume_keywords = ranker.extract_keywords(resume)
        matching_keywords = job_keywords.intersection(resume_keywords)
        
        print(f"\n🏆 Rank #{result['rank']}: {name}")
        print(f"   Overall Score: {result['composite_score']}")
        print(f"   Matching Keywords: {', '.join(sorted(matching_keywords)[:8])}")
        
        # Show skills found
        skills_found = [skill for skill in ranker.tech_skills if skill in resume.lower()]
        if skills_found:
            print(f"   Technical Skills: {', '.join(skills_found[:5])}")

def main():
    """Run the simple demo."""
    demo_simple_ranking()
    
    print(f"\n✅ Simple demo completed!")
    print(f"\nFor the full-featured version:")
    print(f"1. Install dependencies: pip install -r requirements.txt")
    print(f"2. Run: python example_usage.py")

if __name__ == "__main__":
    main()