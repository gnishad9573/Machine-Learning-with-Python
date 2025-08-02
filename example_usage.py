#!/usr/bin/env python3
"""
Example usage of the Resume Ranker system.

This script demonstrates how to use the ResumeRanker class to rank resumes
against job descriptions using various algorithms and scoring methods.
"""

import sys
import json
from resume_ranker import ResumeRanker
from text_preprocessing import ResumeTextProcessor, load_sample_data

def main():
    """
    Main function demonstrating resume ranking functionality.
    """
    print("🔍 Resume Ranker Demo")
    print("=" * 50)
    
    # Initialize the resume ranker
    print("Initializing Resume Ranker...")
    ranker = ResumeRanker()
    processor = ResumeTextProcessor()
    
    # Load sample data
    print("Loading sample data...")
    sample_data = load_sample_data()
    resumes = sample_data['resumes']
    job_descriptions = sample_data['job_descriptions']
    
    # Demo 1: Rank resumes for Data Scientist position
    print("\n" + "=" * 50)
    print("📊 Demo 1: Ranking for Senior Data Scientist Position")
    print("=" * 50)
    
    job_desc_1 = job_descriptions[0]  # Data Scientist job
    print(f"Job Description Preview: {job_desc_1[:200]}...")
    
    # Get rankings
    print("\nRanking resumes...")
    rankings_1 = ranker.rank_resumes(resumes, job_desc_1)
    print("\nRanking Results:")
    print(rankings_1.to_string(index=False))
    
    # Get detailed analysis for top resumes
    print("\n📋 Detailed Analysis of Top 3 Resumes:")
    top_resumes_1 = ranker.get_top_resumes(resumes, job_desc_1, top_n=3)
    
    print(f"\nJob Keywords: {', '.join(top_resumes_1['job_keywords'][:10])}")
    print(f"Total Resumes Analyzed: {top_resumes_1['total_resumes']}")
    
    for resume_data in top_resumes_1['top_resumes']:
        print(f"\n🏆 Rank #{resume_data['rank']}: {resume_data['resume_id']}")
        print(f"   Composite Score: {resume_data['composite_score']}")
        print(f"   TF-IDF Similarity: {resume_data['tfidf_similarity']}")
        print(f"   Keyword Match: {resume_data['keyword_match_score']}")
        print(f"   Skill Match: {resume_data['skill_match_score']}")
        print(f"   Matching Keywords: {', '.join(resume_data['matching_keywords'])}")
    
    # Demo 2: Rank resumes for ML Engineer position
    print("\n" + "=" * 50)
    print("🤖 Demo 2: Ranking for ML Engineer - Computer Vision Position")
    print("=" * 50)
    
    job_desc_2 = job_descriptions[1]  # ML Engineer job
    print(f"Job Description Preview: {job_desc_2[:200]}...")
    
    # Custom weights for ML Engineer position (emphasize skills more)
    custom_weights = {
        'tfidf_similarity': 0.3,
        'keyword_match': 0.3,
        'skill_match': 0.4
    }
    
    print(f"\nUsing custom weights: {custom_weights}")
    rankings_2 = ranker.rank_resumes(resumes, job_desc_2, weights=custom_weights)
    print("\nRanking Results:")
    print(rankings_2.to_string(index=False))
    
    # Demo 3: Analyze individual resume skills
    print("\n" + "=" * 50)
    print("🔧 Demo 3: Resume Skills Analysis")
    print("=" * 50)
    
    for i, resume in enumerate(resumes):
        print(f"\n📄 Resume {i+1} Analysis:")
        
        # Extract contact info
        contact_info = processor.extract_contact_info(resume)
        print(f"   Contact: {contact_info['email']}")
        
        # Extract skills by category
        skills = processor.extract_skills_by_category(resume)
        print(f"   Programming Languages: {', '.join(skills['programming_languages'])}")
        print(f"   Frameworks: {', '.join(skills['frameworks'][:5])}")  # Show first 5
        print(f"   Cloud Platforms: {', '.join(skills['cloud_platforms'])}")
        
        # Extract experience years
        experience = processor.extract_experience_years(resume)
        if experience:
            print(f"   Experience: {experience} years")
        
        # Extract education
        education = processor.extract_education_level(resume)
        print(f"   Education: {', '.join(education)}")
    
    # Demo 4: Compare different scoring methods
    print("\n" + "=" * 50)
    print("⚖️  Demo 4: Comparing Different Scoring Methods")
    print("=" * 50)
    
    # Test different weight combinations
    weight_configs = [
        {'name': 'TF-IDF Heavy', 'weights': {'tfidf_similarity': 0.7, 'keyword_match': 0.2, 'skill_match': 0.1}},
        {'name': 'Keyword Heavy', 'weights': {'tfidf_similarity': 0.2, 'keyword_match': 0.6, 'skill_match': 0.2}},
        {'name': 'Skill Heavy', 'weights': {'tfidf_similarity': 0.2, 'keyword_match': 0.2, 'skill_match': 0.6}},
        {'name': 'Balanced', 'weights': {'tfidf_similarity': 0.33, 'keyword_match': 0.33, 'skill_match': 0.34}}
    ]
    
    job_desc = job_descriptions[0]  # Use Data Scientist job
    
    for config in weight_configs:
        print(f"\n{config['name']} Configuration:")
        rankings = ranker.rank_resumes(resumes, job_desc, weights=config['weights'])
        top_3 = rankings.head(3)[['rank', 'resume_id', 'composite_score']]
        print(top_3.to_string(index=False))

def interactive_mode():
    """
    Interactive mode for testing with custom resumes and job descriptions.
    """
    print("\n" + "=" * 50)
    print("🎯 Interactive Mode")
    print("=" * 50)
    print("Enter your own resume texts and job description to test the ranker.")
    print("Type 'quit' to exit interactive mode.\n")
    
    ranker = ResumeRanker()
    
    # Get job description
    print("Enter job description (end with empty line):")
    job_desc_lines = []
    while True:
        line = input()
        if line.strip() == "":
            break
        job_desc_lines.append(line)
    
    job_description = "\n".join(job_desc_lines)
    
    if not job_description.strip():
        print("No job description provided. Exiting interactive mode.")
        return
    
    # Get resumes
    resumes = []
    resume_ids = []
    
    while True:
        print(f"\nEnter resume #{len(resumes) + 1} (or 'done' to finish, 'quit' to exit):")
        resume_lines = []
        while True:
            line = input()
            if line.strip().lower() in ['done', 'quit']:
                break
            if line.strip() == "":
                if resume_lines:  # Only break if we have some content
                    break
            else:
                resume_lines.append(line)
        
        if line.strip().lower() == 'quit':
            return
        elif line.strip().lower() == 'done':
            break
        
        resume_text = "\n".join(resume_lines)
        if resume_text.strip():
            resumes.append(resume_text)
            resume_ids.append(f"Resume_{len(resumes)}")
    
    if not resumes:
        print("No resumes provided. Exiting interactive mode.")
        return
    
    # Rank the resumes
    print(f"\nRanking {len(resumes)} resumes...")
    rankings = ranker.rank_resumes(resumes, job_description, resume_ids)
    print("\nResults:")
    print(rankings.to_string(index=False))
    
    # Show detailed analysis
    top_analysis = ranker.get_top_resumes(resumes, job_description, 
                                         top_n=min(3, len(resumes)), 
                                         resume_ids=resume_ids)
    
    print(f"\nDetailed Analysis:")
    print(f"Job Keywords: {', '.join(top_analysis['job_keywords'][:10])}")
    
    for resume_data in top_analysis['top_resumes']:
        print(f"\n🏆 {resume_data['resume_id']} (Rank #{resume_data['rank']}):")
        print(f"   Overall Score: {resume_data['composite_score']}")
        print(f"   Matching Keywords: {', '.join(resume_data['matching_keywords'])}")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--interactive":
        interactive_mode()
    else:
        main()
        
        # Ask if user wants to try interactive mode
        print("\n" + "=" * 50)
        choice = input("Would you like to try interactive mode with your own data? (y/n): ")
        if choice.lower().startswith('y'):
            interactive_mode()
        
    print("\n✅ Demo completed! Thanks for trying the Resume Ranker!")