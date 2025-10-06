# CORD-19 Metadata Analysis Report

## Objective
To explore, clean, and analyze the **CORD-19 metadata dataset** in order to identify publication trends, top journals, and research focus areas during the COVID-19 pandemic.

---

## Workflow

### 1. Data Loading & Exploration
- Loaded `metadata.csv` into pandas.  
- Inspected dataset shape, column types, and missing values.  
- Generated summary statistics to understand numerical fields.  

### 2. Data Cleaning & Preparation
- Dropped columns with more than **80% missing values**.  
- Removed rows missing **titles** or **abstracts**.  
- Converted `publish_time` to datetime format and extracted **publication year**.  
- Created new feature: `abstract_word_count`.  
- Saved cleaned dataset as `metadata_cleaned.csv`.  

### 3. Analysis & Visualization
- **Publications Over Time**: Sharp rise in 2020 corresponding to the pandemic onset.  
- **Top Journals**: *BMJ, Nature, The Lancet, Journal of Virology* dominated COVID-19 publications.  
- **Frequent Words in Titles**: Word cloud highlighted “covid”, “sars”, “coronavirus”, “treatment”, “pandemic”.  
- **Sources**: Most papers originated from *PubMed* and *WHO* repositories.  

---

## Key Findings
- COVID-19 research activity **peaked in 2020**.  
- A relatively small group of journals published the majority of articles.  
- Research titles focused heavily on **“COVID-19”, “SARS-CoV-2”, and pandemic response**.  

---

## Reflection

### Challenges
- The dataset was **large and messy**, with many missing fields.  
- **Date parsing** was difficult due to inconsistent formatting.  
- Generating meaningful word clouds required handling **stopwords** and noisy text.  

### Learning
- Learned to build a **complete data pipeline**: Load → Clean → Analyze → Visualize.  
- Gained experience in **missing data handling** (dropping vs imputing).  
- Understood the importance of **data preprocessing** before visualization.  
- Improved skills in presenting insights using **Matplotlib, Seaborn, and WordCloud**.  

---

## Deliverables
- **Code**: `cord19_pipeline.py` (full workflow pipeline).  
- **Cleaned Data**: `metadata_cleaned.csv`.  
- **Visualizations**:  
  - `publications_over_time.png`  
  - `top_journals.png`  
  - `title_wordcloud.png`  
  - `source_distribution.png`  
- **Report**: `REPORT.md`.  
