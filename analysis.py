import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import re

#-------------------Data Loading and Basic Exploration------------------------

# Loading CSV into DataFrame
df = pd.read_csv(r"C:\Users\USER\OneDrive\Desktop\metadata.csv")

# Showing the first 5 rows
print(df.head())

# Showing basic info (columns, data types, non-null counts)
print("\n--- DataFrame Info ---")
print(df.info())

# Number of rows and columns
print("DataFrame Dimensions:")
print(df.shape)

# Data types of each column
print("\n Data Types of Each Column:")
print(df.dtypes)

# Counting missing values per column
print("\n Missing Values:")
print(df.isnull().sum())

# Basic descriptive statistics
print("\n Basic Statistics:")
print(df.describe())

print("\n Quick Overview:")
df.info()

#---------------------Data Cleaning and Preparation--------------------------

# Identify missing values per column
missing_values = df.isnull().sum()

# Showing only columns with missing values
print("Columns with Missing Values:")
print(missing_values[missing_values > 0])

# Percentage of missing values per column
missing_percent = (df.isnull().mean() * 100).round(2)
print("\n Percentage of Missing Values:")
print(missing_percent[missing_percent > 0])

# Drop rows with any missing values
df_cleaned = df.dropna()

print("Cleaned dataset shape:", df_cleaned.shape)
df_cleaned.head()


# Word count of abstract
df_cleaned['abstract_word_count'] = df_cleaned['abstract'].apply(
    lambda x: len(str(x).split()) if pd.notnull(x) else 0
)

# Character count of title
df_cleaned['title_length'] = df_cleaned['title'].apply(
    lambda x: len(str(x)) if pd.notnull(x) else 0
)

#df_cleaned.to_csv('prepared_metadata.csv', index=False)
print("Data preparation complete! Saved as prepared_metadata.csv")

#-------------------------Data Analysis and Visualization----------------------------

top_journals = df_cleaned['journal'].value_counts().head(10)

print("Top Journals Publishing COVID-19 Research:")
print(top_journals)



# Combine all titles into one string
all_titles = " ".join(df_cleaned['title'].dropna()).lower()

# Remove punctuation and split into words
words = re.findall(r'\b[a-z]{3,}\b', all_titles)

# Count most common words (excluding common ones)
common_words = Counter(words)

# Define a few stopwords to ignore
stopwords = {'the','and','for','with','from','covid','virus','sars','study','coronavirus','2019','case'}

filtered_words = [(word, count) for word, count in common_words.items() if word not in stopwords]

# Sort and take top 10
top_words = sorted(filtered_words, key=lambda x: x[1], reverse=True)[:10]

print("Most Frequent Words in Titles:")
for word, count in top_words:
    print(f"{word}: {count}")


# Top 10 journals
top_journals = df_cleaned['journal'].value_counts().head(10)

plt.figure(figsize=(10,6))
sns.barplot(x=top_journals.values, y=top_journals.index, palette='viridis')
plt.title("Top 10 Journals Publishing COVID-19 Research", fontsize=14, weight='bold')
plt.xlabel("Number of Papers")
plt.ylabel("Journal Name")
plt.tight_layout()
plt.show()

from wordcloud import WordCloud, STOPWORDS

# Combine all titles
text = " ".join(title for title in df_cleaned['title'].dropna())

# Define stopwords
stopwords = set(STOPWORDS)
stopwords.update(["covid", "19", "sars", "coronavirus", "study", "case"])

# Generate word cloud
wordcloud = WordCloud(width=1000, height=600, background_color='white', 
                      stopwords=stopwords, colormap='cool').generate(text)

# Display
plt.figure(figsize=(10,6))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis("off")
plt.title("Most Common Words in Paper Titles", fontsize=14, weight='bold')
plt.show()


plt.figure(figsize=(10,6))
sns.histplot(df_cleaned['journal'].value_counts(), bins=20, kde=True, color='skyblue')
plt.title("Distribution of Paper Counts by Journal", fontsize=14, weight='bold')
plt.xlabel("Number of Papers per Journal")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

#---------------------------Streamlit Application------------------------------------



