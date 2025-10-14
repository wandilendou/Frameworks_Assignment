# COVID-19 Publications Analysis Report

## 1. Objective

The goal of this project was to analyze a dataset of COVID-19–related research papers to identify publication trends, popular journals, and frequently used words in paper titles.  
The process included **data cleaning**, **exploration**, **visualization**, and finally presenting results in an **interactive Streamlit dashboard**.

---

## 2. Key Findings

### Publication Trends

- The number of publications increased sharply between **2020 and 2021**, showing the global research community’s rapid response to the COVID-19 pandemic.
- A gradual decline is observed after 2022, possibly as research focus diversified post-pandemic.

### Top Journals

- Journals such as _BMJ_, _Nature_, and _PLOS ONE_ published the largest number of COVID-19–related papers.
- Most of the top journals are **open-access**, indicating a push for publicly available research.

### Common Themes (Title Word Frequency)

- The most frequent words in paper titles include **“COVID,” “infection,” “health,” “pandemic,”** and **“response.”**
- These reflect the scientific community’s emphasis on **public health impact** and **disease control**.

---

## 3. Data Cleaning & Preparation

- Removed missing values in crucial fields such as `title`, `publish_time`, and `journal`.
- Added a derived column for **word count** of titles to help measure text characteristics.

---

## 4. Tools & Libraries Used

- **Pandas** → Data loading, cleaning, and transformation.
- **Matplotlib** & **Seaborn** → Data visualization and trend plotting.
- **WordCloud** → Visual representation of title keywords.
- **Streamlit** → Interactive dashboard for displaying analysis.

---

## 5. Reflections, Challenges & Learnings

### Challenges Faced:

- Handling **missing or incomplete data** — deciding between dropping or filling rows.
- Parsing and cleaning **date columns** that were not in a standard format.
- Dealing with **large CSV file sizes** which required optimized reading and memory handling.
- Managing dependencies (e.g., installing `wordcloud`, handling permission issues).

### What I Learned:

- How to **structure a full data analysis pipeline** — from raw CSV to interactive app.
- How to use **Pandas, Matplotlib, and Seaborn** effectively for EDA (Exploratory Data Analysis).
- The power of **Streamlit** in quickly transforming data scripts into user-friendly dashboards.
- The importance of **data cleaning and normalization** before analysis.
- Writing **modular, reusable code** that connects data science logic with visualization.

---

## 6. Future Improvements

- Integrate NLP (Natural Language Processing) to extract research themes automatically.
- Add a search or filter option in Streamlit to explore specific journals or years.
- Use machine learning to predict research trends or categorize publications by topic.
