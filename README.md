# Resume Ranker 🔍

A comprehensive Python-based resume ranking system that intelligently ranks resumes against job descriptions using multiple machine learning algorithms and natural language processing techniques.

## Features ✨

- **Multiple Ranking Algorithms**: TF-IDF cosine similarity, keyword matching, and skill-specific scoring
- **Intelligent Text Processing**: Advanced preprocessing with NLTK for optimal matching
- **Flexible Scoring**: Customizable weights for different ranking criteria
- **Detailed Analysis**: Comprehensive reporting with matching keywords and scores
- **Contact Information Extraction**: Automatic parsing of emails, phones, LinkedIn, etc.
- **Skill Categorization**: Organized skill extraction by programming languages, frameworks, tools, etc.
- **Interactive Mode**: Test with your own resumes and job descriptions
- **Sample Data Included**: Ready-to-run examples with realistic sample data

## Quick Start 🚀

### Installation

1. Clone or download this project
2. Install dependencies:
```bash
pip install -r requirements.txt
```

### Basic Usage

```python
from resume_ranker import ResumeRanker
from text_preprocessing import load_sample_data

# Initialize the ranker
ranker = ResumeRanker()

# Load sample data
data = load_sample_data()
resumes = data['resumes']
job_description = data['job_descriptions'][0]

# Rank resumes
rankings = ranker.rank_resumes(resumes, job_description)
print(rankings)

# Get detailed analysis of top resumes
top_analysis = ranker.get_top_resumes(resumes, job_description, top_n=3)
print(top_analysis)
```

### Run the Demo

```bash
# Run complete demo with sample data
python example_usage.py

# Run interactive mode with your own data
python example_usage.py --interactive
```

## Core Components 🏗️

### 1. ResumeRanker Class

The main ranking engine with three scoring algorithms:

- **TF-IDF Similarity**: Calculates semantic similarity using TF-IDF vectors and cosine similarity
- **Keyword Match Score**: Measures overlap between job requirements and resume keywords
- **Skill Match Score**: Specifically evaluates technical skills and competencies

### 2. Text Preprocessing

Advanced text cleaning and feature extraction:

- Contact information parsing (email, phone, LinkedIn, GitHub)
- Skill categorization by type (programming languages, frameworks, databases, etc.)
- Experience years extraction
- Education level detection
- Resume section parsing (summary, experience, education, skills, projects)

### 3. Flexible Scoring System

Customize ranking weights based on your priorities:

```python
# Example: Emphasize skills for technical positions
custom_weights = {
    'tfidf_similarity': 0.3,
    'keyword_match': 0.3,
    'skill_match': 0.4
}

rankings = ranker.rank_resumes(resumes, job_description, weights=custom_weights)
```

## API Reference 📚

### ResumeRanker Methods

#### `rank_resumes(resumes, job_description, resume_ids=None, weights=None)`
Rank a list of resumes against a job description.

**Parameters:**
- `resumes`: List of resume texts (strings)
- `job_description`: Job description text (string)
- `resume_ids`: Optional list of resume identifiers
- `weights`: Optional dictionary with scoring weights

**Returns:** pandas DataFrame with rankings and scores

#### `get_top_resumes(resumes, job_description, top_n=5, resume_ids=None)`
Get detailed analysis of top N resumes.

**Parameters:**
- `resumes`: List of resume texts
- `job_description`: Job description text
- `top_n`: Number of top resumes to analyze
- `resume_ids`: Optional list of resume identifiers

**Returns:** Dictionary with detailed analysis and matching keywords

### ResumeTextProcessor Methods

#### `extract_contact_info(resume_text)`
Extract contact information from resume.

**Returns:** Dictionary with email, phone, LinkedIn, and GitHub

#### `extract_skills_by_category(text)`
Extract and categorize skills from text.

**Returns:** Dictionary with skills grouped by category

#### `extract_experience_years(resume_text)`
Estimate years of experience from resume.

**Returns:** Integer representing years of experience

## Example Output 📊

```
Ranking Results:
   rank resume_id  composite_score  tfidf_similarity  keyword_match_score  skill_match_score
0     1  Resume_1            0.745             0.832                0.720              0.680
1     2  Resume_3            0.612             0.591                0.650              0.595
2     3  Resume_2            0.445             0.389                0.520              0.425

Detailed Analysis:
🏆 Rank #1: Resume_1
   Composite Score: 0.745
   TF-IDF Similarity: 0.832
   Keyword Match: 0.720
   Skill Match: 0.680
   Matching Keywords: python, machine learning, tensorflow, sql, aws
```

## Customization Options ⚙️

### Custom Skill Keywords

```python
# Define domain-specific skills
custom_skills = ['react', 'vue.js', 'node.js', 'mongodb', 'docker']
skill_score = ranker.calculate_skill_match_score(resume, job_desc, custom_skills)
```

### Custom Weights

```python
# Different weight configurations for different roles
weights_technical = {'tfidf_similarity': 0.2, 'keyword_match': 0.3, 'skill_match': 0.5}
weights_management = {'tfidf_similarity': 0.5, 'keyword_match': 0.4, 'skill_match': 0.1}
weights_balanced = {'tfidf_similarity': 0.33, 'keyword_match': 0.33, 'skill_match': 0.34}
```

## Advanced Features 🔬

### Preprocessing Options

The system automatically handles:
- Text cleaning and normalization
- Stopword removal and lemmatization
- Contact information extraction
- Skill categorization
- Experience level detection

### Scoring Algorithms

1. **TF-IDF Cosine Similarity**
   - Creates vector representations of text
   - Measures semantic similarity
   - Best for overall content matching

2. **Keyword Match Score**
   - Extracts important keywords using TF-IDF
   - Calculates overlap percentage
   - Great for specific requirement matching

3. **Skill Match Score**
   - Focuses on technical skills and competencies
   - Customizable skill dictionaries
   - Essential for technical positions

## Performance Tips 💡

- For large datasets (100+ resumes), consider preprocessing text once and reusing
- Use custom skill keywords for domain-specific matching
- Adjust weights based on position requirements (technical vs. management)
- Regular expressions can be customized for specific resume formats

## Contributing 🤝

Feel free to contribute by:
- Adding new scoring algorithms
- Improving text preprocessing
- Expanding skill dictionaries
- Adding support for different resume formats

## Dependencies 📦

- numpy >= 1.21.0
- pandas >= 1.3.0
- scikit-learn >= 1.0.0
- nltk >= 3.7

Optional enhancements:
- sentence-transformers (for advanced embeddings)
- spacy (for enhanced NLP)

## License 📄

This project is open source and available under the MIT License.

---

**Happy Resume Ranking! 🎯**
