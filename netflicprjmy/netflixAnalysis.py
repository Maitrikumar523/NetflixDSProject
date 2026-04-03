import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# Data Loading
# -------------------------------
netflix_data = pd.read_csv("netflix_titles.csv")

print(netflix_data.head())

# -------------------------------
# Data Understanding
# -------------------------------
print(netflix_data.info())
print(netflix_data.isnull().sum())

# -------------------------------
# Data Cleaning
# -------------------------------

# Drop missing values
clean_netflix = netflix_data.dropna()

# Convert date_added to datetime
clean_netflix = clean_netflix.copy()

# Remove extra spaces
clean_netflix['date_added'] = clean_netflix['date_added'].str.strip()

# Convert safely
clean_netflix['date_added'] = pd.to_datetime(clean_netflix['date_added'], errors='coerce')

# Extract year added
clean_netflix['year_added'] = clean_netflix['date_added'].dt.year

# -------------------------------
# EDA (Analysis)
# -------------------------------

# 1. Movies vs TV Shows count
content_type = clean_netflix['type'].value_counts()
print("Content Type:\n", content_type)

# 2. Top 5 countries
top_countries = clean_netflix['country'].value_counts().head(5)
print("Top Countries:\n", top_countries)

# 3. Most common ratings
ratings = clean_netflix['rating'].value_counts().head(5)
print("Top Ratings:\n", ratings)

# -------------------------------
# Visualization
# -------------------------------

# Movies vs TV Shows
content_type.plot(kind='bar')
plt.title("Movies vs TV Shows")
plt.xlabel("Type")
plt.ylabel("Count")
plt.show()

# Top countries
top_countries.plot(kind='bar')
plt.title("Top 5 Content Producing Countries")
plt.xlabel("Country")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.show()

# Ratings distribution
ratings.plot(kind='bar')
plt.title("Most Common Ratings")
plt.xlabel("Rating")
plt.ylabel("Count")
plt.show()
