import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud, STOPWORDS

# -----------------------------
# Load Cleaned Data
# -----------------------------
@st.cache_data
def load_data():
    return pd.read_csv(r"C:\Users\USER\OneDrive\Desktop\metadata.csv")

df_cleaned = load_data()

# -----------------------------
# Page Layout
# -----------------------------
st.title("COVID-19 Research Data Explorer")
st.markdown("""
Explore COVID-19 research publications interactively.  
Use the filters below to discover trends, top journals, and common research themes.
""")

# -----------------------------
# Sidebar Filters
# -----------------------------
st.sidebar.header("🔍 Filters")

# Year filter (if 'year' column exists)
if 'year' in df_cleaned.columns:
    years = sorted(df_cleaned['year'].dropna().unique())
    selected_years = st.sidebar.multiselect("Select Year(s)", years, default=years[-3:] if len(years) > 3 else years)
    df_filtered = df_cleaned[df_cleaned['year'].isin(selected_years)]
else:
    df_filtered = df_cleaned.copy()

# Journal filter
if 'journal' in df_filtered.columns:
    journals = sorted(df_filtered['journal'].dropna().unique())
    selected_journal = st.sidebar.selectbox("Select a Journal", ["All"] + journals)
    if selected_journal != "All":
        df_filtered = df_filtered[df_filtered['journal'] == selected_journal]

# -----------------------------
# Data Preview
# -----------------------------
st.subheader("Sample of the Data")
st.dataframe(df_filtered.head(10))

# -----------------------------
# Visualization: Top Journals
# -----------------------------
st.subheader("Top 10 Journals Publishing COVID-19 Research")

top_journals = df_filtered['journal'].value_counts().head(10)

fig, ax = plt.subplots(figsize=(10,6))
sns.barplot(x=top_journals.values, y=top_journals.index, palette='viridis', ax=ax)
ax.set_title("Top 10 Journals", fontsize=14, weight='bold')
ax.set_xlabel("Number of Papers")
ax.set_ylabel("Journal Name")
st.pyplot(fig)

# -----------------------------
# Word Cloud of Titles
# -----------------------------
st.subheader("Word Cloud of Paper Titles")

text = " ".join(title for title in df_filtered['title'].dropna())
stopwords = set(STOPWORDS)
stopwords.update(["covid", "19", "sars", "coronavirus", "study", "case"])

wordcloud = WordCloud(width=1000, height=600, background_color='white',
                      stopwords=stopwords, colormap='cool').generate(text)

fig, ax = plt.subplots(figsize=(10,6))
ax.imshow(wordcloud, interpolation='bilinear')
ax.axis("off")
st.pyplot(fig)

# -----------------------------
# Distribution of Papers by Journal
# -----------------------------
st.subheader("Distribution of Paper Counts by Journal")

fig, ax = plt.subplots(figsize=(10,6))
sns.histplot(df_filtered['journal'].value_counts(), bins=20, kde=True, color='skyblue', ax=ax)
ax.set_title("Distribution of Paper Counts by Journal", fontsize=14, weight='bold')
ax.set_xlabel("Number of Papers per Journal")
ax.set_ylabel("Frequency")
st.pyplot(fig)

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")
st.markdown("**Built with Streamlit, Pandas, and Matplotlib**")
