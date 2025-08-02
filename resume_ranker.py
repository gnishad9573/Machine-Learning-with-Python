import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from typing import List, Dict, Tuple, Optional
import re
from collections import Counter
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
import warnings
warnings.filterwarnings('ignore')

class ResumeRanker:
    """
    A comprehensive resume ranking system that ranks resumes against job descriptions
    using multiple algorithms and scoring methods.
    """
    
    def __init__(self, download_nltk_data: bool = True):
        """
        Initialize the ResumeRanker with necessary NLP tools.
        
        Args:
            download_nltk_data: Whether to download required NLTK data
        """
        if download_nltk_data:
            self._download_nltk_requirements()
        
        self.stop_words = set(stopwords.words('english'))
        self.lemmatizer = WordNetLemmatizer()
        self.tfidf_vectorizer = None
        self.job_description_vector = None
        
    def _download_nltk_requirements(self):
        """Download required NLTK data."""
        try:
            nltk.download('punkt', quiet=True)
            nltk.download('stopwords', quiet=True)
            nltk.download('wordnet', quiet=True)
            nltk.download('averaged_perceptron_tagger', quiet=True)
        except Exception as e:
            print(f"Warning: Could not download NLTK data: {e}")
    
    def preprocess_text(self, text: str) -> str:
        """
        Preprocess text by cleaning, tokenizing, removing stopwords, and lemmatizing.
        
        Args:
            text: Raw text to preprocess
            
        Returns:
            Preprocessed text string
        """
        if not text or not isinstance(text, str):
            return ""
        
        # Convert to lowercase and remove special characters
        text = re.sub(r'[^a-zA-Z\s]', ' ', text.lower())
        
        # Tokenize
        tokens = word_tokenize(text)
        
        # Remove stopwords and lemmatize
        processed_tokens = [
            self.lemmatizer.lemmatize(token) 
            for token in tokens 
            if token not in self.stop_words and len(token) > 2
        ]
        
        return ' '.join(processed_tokens)
    
    def extract_keywords(self, text: str, top_n: int = 20) -> List[str]:
        """
        Extract important keywords from text using TF-IDF.
        
        Args:
            text: Text to extract keywords from
            top_n: Number of top keywords to return
            
        Returns:
            List of top keywords
        """
        processed_text = self.preprocess_text(text)
        
        # Create TF-IDF vectorizer for keyword extraction
        vectorizer = TfidfVectorizer(
            max_features=1000,
            ngram_range=(1, 2),
            min_df=1
        )
        
        try:
            tfidf_matrix = vectorizer.fit_transform([processed_text])
            feature_names = vectorizer.get_feature_names_out()
            tfidf_scores = tfidf_matrix.toarray()[0]
            
            # Get top keywords
            keyword_scores = list(zip(feature_names, tfidf_scores))
            keyword_scores.sort(key=lambda x: x[1], reverse=True)
            
            return [keyword for keyword, score in keyword_scores[:top_n] if score > 0]
        except:
            # Fallback to simple word frequency
            words = processed_text.split()
            word_freq = Counter(words)
            return [word for word, freq in word_freq.most_common(top_n)]
    
    def calculate_tfidf_similarity(self, resumes: List[str], job_description: str) -> List[float]:
        """
        Calculate TF-IDF cosine similarity between resumes and job description.
        
        Args:
            resumes: List of resume texts
            job_description: Job description text
            
        Returns:
            List of similarity scores for each resume
        """
        # Preprocess all texts
        processed_resumes = [self.preprocess_text(resume) for resume in resumes]
        processed_job_desc = self.preprocess_text(job_description)
        
        # Combine all texts for TF-IDF fitting
        all_texts = processed_resumes + [processed_job_desc]
        
        # Create TF-IDF vectors
        self.tfidf_vectorizer = TfidfVectorizer(
            max_features=5000,
            ngram_range=(1, 2),
            min_df=1,
            max_df=0.8
        )
        
        tfidf_matrix = self.tfidf_vectorizer.fit_transform(all_texts)
        
        # Get job description vector (last one)
        self.job_description_vector = tfidf_matrix[-1]
        
        # Calculate similarities
        similarities = []
        for i in range(len(resumes)):
            resume_vector = tfidf_matrix[i]
            similarity = cosine_similarity(resume_vector, self.job_description_vector)[0][0]
            similarities.append(similarity)
        
        return similarities
    
    def calculate_keyword_match_score(self, resume: str, job_description: str) -> float:
        """
        Calculate keyword match score between resume and job description.
        
        Args:
            resume: Resume text
            job_description: Job description text
            
        Returns:
            Keyword match score (0-1)
        """
        # Extract keywords from job description
        job_keywords = set(self.extract_keywords(job_description, 30))
        resume_keywords = set(self.extract_keywords(resume, 50))
        
        if not job_keywords:
            return 0.0
        
        # Calculate overlap
        common_keywords = job_keywords.intersection(resume_keywords)
        match_score = len(common_keywords) / len(job_keywords)
        
        return min(match_score, 1.0)  # Cap at 1.0
    
    def calculate_skill_match_score(self, resume: str, job_description: str, 
                                  skill_keywords: Optional[List[str]] = None) -> float:
        """
        Calculate skill-specific match score.
        
        Args:
            resume: Resume text
            job_description: Job description text
            skill_keywords: List of important skill keywords to look for
            
        Returns:
            Skill match score (0-1)
        """
        if skill_keywords is None:
            # Common technical skills
            skill_keywords = [
                'python', 'java', 'javascript', 'sql', 'machine learning', 'data science',
                'tensorflow', 'pytorch', 'pandas', 'numpy', 'scikit-learn', 'aws', 'azure',
                'docker', 'kubernetes', 'git', 'react', 'angular', 'node.js', 'mongodb',
                'postgresql', 'mysql', 'hadoop', 'spark', 'tableau', 'power bi', 'excel',
                'communication', 'leadership', 'project management', 'agile', 'scrum'
            ]
        
        resume_lower = resume.lower()
        job_desc_lower = job_description.lower()
        
        # Find skills mentioned in job description
        job_skills = [skill for skill in skill_keywords if skill.lower() in job_desc_lower]
        
        if not job_skills:
            return 0.0
        
        # Find matching skills in resume
        resume_skills = [skill for skill in job_skills if skill.lower() in resume_lower]
        
        return len(resume_skills) / len(job_skills)
    
    def rank_resumes(self, resumes: List[str], job_description: str, 
                    resume_ids: Optional[List[str]] = None,
                    weights: Optional[Dict[str, float]] = None) -> pd.DataFrame:
        """
        Rank resumes against a job description using multiple scoring methods.
        
        Args:
            resumes: List of resume texts
            job_description: Job description text
            resume_ids: Optional list of resume identifiers
            weights: Optional weights for different scoring methods
            
        Returns:
            DataFrame with rankings and scores
        """
        if not resumes:
            return pd.DataFrame()
        
        if resume_ids is None:
            resume_ids = [f"Resume_{i+1}" for i in range(len(resumes))]
        
        if weights is None:
            weights = {
                'tfidf_similarity': 0.4,
                'keyword_match': 0.3,
                'skill_match': 0.3
            }
        
        # Calculate different scores
        print("Calculating TF-IDF similarities...")
        tfidf_scores = self.calculate_tfidf_similarity(resumes, job_description)
        
        print("Calculating keyword match scores...")
        keyword_scores = [
            self.calculate_keyword_match_score(resume, job_description) 
            for resume in resumes
        ]
        
        print("Calculating skill match scores...")
        skill_scores = [
            self.calculate_skill_match_score(resume, job_description) 
            for resume in resumes
        ]
        
        # Calculate weighted composite score
        composite_scores = []
        for i in range(len(resumes)):
            composite_score = (
                weights['tfidf_similarity'] * tfidf_scores[i] +
                weights['keyword_match'] * keyword_scores[i] +
                weights['skill_match'] * skill_scores[i]
            )
            composite_scores.append(composite_score)
        
        # Create results DataFrame
        results_df = pd.DataFrame({
            'resume_id': resume_ids,
            'tfidf_similarity': tfidf_scores,
            'keyword_match_score': keyword_scores,
            'skill_match_score': skill_scores,
            'composite_score': composite_scores
        })
        
        # Sort by composite score (descending)
        results_df = results_df.sort_values('composite_score', ascending=False).reset_index(drop=True)
        results_df['rank'] = range(1, len(results_df) + 1)
        
        # Reorder columns
        results_df = results_df[['rank', 'resume_id', 'composite_score', 'tfidf_similarity', 
                                'keyword_match_score', 'skill_match_score']]
        
        return results_df
    
    def get_top_resumes(self, resumes: List[str], job_description: str,
                       top_n: int = 5, resume_ids: Optional[List[str]] = None) -> Dict:
        """
        Get top N ranked resumes with detailed analysis.
        
        Args:
            resumes: List of resume texts
            job_description: Job description text
            top_n: Number of top resumes to return
            resume_ids: Optional list of resume identifiers
            
        Returns:
            Dictionary with top resumes and analysis
        """
        rankings = self.rank_resumes(resumes, job_description, resume_ids)
        top_rankings = rankings.head(top_n)
        
        # Extract keywords from job description for analysis
        job_keywords = self.extract_keywords(job_description, 20)
        
        result = {
            'job_keywords': job_keywords,
            'total_resumes': len(resumes),
            'top_resumes': []
        }
        
        for _, row in top_rankings.iterrows():
            resume_idx = int(row['resume_id'].split('_')[1]) - 1 if 'Resume_' in row['resume_id'] else 0
            if resume_idx < len(resumes):
                resume_keywords = self.extract_keywords(resumes[resume_idx], 15)
                matching_keywords = set(job_keywords).intersection(set(resume_keywords))
                
                result['top_resumes'].append({
                    'resume_id': row['resume_id'],
                    'rank': int(row['rank']),
                    'composite_score': round(row['composite_score'], 3),
                    'tfidf_similarity': round(row['tfidf_similarity'], 3),
                    'keyword_match_score': round(row['keyword_match_score'], 3),
                    'skill_match_score': round(row['skill_match_score'], 3),
                    'matching_keywords': list(matching_keywords),
                    'resume_keywords': resume_keywords[:10]  # Top 10 keywords from resume
                })
        
        return result