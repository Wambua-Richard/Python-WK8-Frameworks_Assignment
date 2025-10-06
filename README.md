You can drop this directly into your submission folder.

# 🦠 CORD-19 Metadata Analysis

## 📌 Project Overview
This project explores and analyzes the **CORD-19 metadata dataset** to uncover research trends, top journals, and frequently used terms during the COVID-19 pandemic.  

The workflow follows a complete **data pipeline**:

**Load → Clean → Analyze → Visualize → Document**

---

## 📂 Project Structure



CORD19_Project/
│
├── cord19_pipeline.py # Master Python script (Parts 1–3)
├── streamlit_app.py # Streamlit interactive dashboard (Part 4)
├── metadata.csv # Original dataset (downloaded separately)
├── metadata_cleaned.csv # Cleaned dataset (generated after preprocessing)
│
├── publications_over_time.png # Visualization: yearly trend
├── top_journals.png # Visualization: top journals
├── title_wordcloud.png # Visualization: word cloud of titles
├── source_distribution.png # Visualization: source distribution
│
├── REPORT.md # Final report (findings + reflection)
└── README.md # Documentation & usage instructions


---

## ⚙️ Requirements

Make sure you have **Python 3.8+** installed.  
Install dependencies using:

```bash
pip install -r requirements.txt

Required Libraries

pandas

numpy

matplotlib

seaborn

wordcloud

streamlit

If you don’t have a requirements.txt, you can install directly:

pip install pandas numpy matplotlib seaborn wordcloud streamlit

▶️ How to Run the Project
1. Run the Full Pipeline (Parts 1–3)
python cord19_pipeline.py


This will:

Load and explore metadata.csv

Clean and preprocess data

Save the cleaned dataset (metadata_cleaned.csv)

Perform analysis

Generate and save visualizations

Outputs:

metadata_cleaned.csv

publications_over_time.png

top_journals.png

title_wordcloud.png

source_distribution.png

2. Run the Streamlit App (Part 4)

To launch the interactive dashboard:

streamlit run streamlit_app.py


Features:

Overview of dataset

Interactive filtering (dropdowns, sliders)

Visualizations of trends and top journals

Word cloud of frequent title words

🧪 Sample Outputs

Publications Over Time: Sharp increase in 2020 reflecting pandemic onset

Top Journals: BMJ, Nature, Lancet dominated

Word Cloud: Highlights terms like COVID, SARS-CoV-2, treatment

Source Distribution: Major contributions from PubMed and WHO

📝 Final Report (Part 5)
Key Findings

COVID-19 research activity peaked in 2020.

A relatively small group of journals published the majority of articles.

Research titles focused heavily on “COVID-19”, “SARS-CoV-2”, and pandemic response.

Challenges

The dataset was large and messy, with many missing fields.

Date parsing was difficult due to inconsistent formatting.

Generating meaningful word clouds required handling stopwords and noisy text.

Learning

Learned to build a complete data pipeline: Load → Clean → Analyze → Visualize.

Gained experience in missing data handling (dropping vs imputing).

Understood the importance of data preprocessing before visualization.

Improved skills in presenting insights using Matplotlib, Seaborn, and WordCloud.

📦 Deliverables

Code: cord19_pipeline.py, streamlit_app.py

Clean Data: metadata_cleaned.csv

Visualizations: .png files

Report: REPORT.md

Documentation: README.md

✨ Reflection

This project demonstrates the end-to-end workflow of real-world data science:

Handling missing and messy data

Building preprocessing pipelines

Extracting insights with analysis and visualization

Deploying findings in an interactive Streamlit app