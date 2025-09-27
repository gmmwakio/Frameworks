import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("metadata.csv")
print("✅ Dataset loaded successfully!")

# Show first few rows
print("\nFirst 5 rows:")
print(df.head())

# Show actual column names
print("\nColumn names in the dataset:")
print(df.columns.tolist())

# Check for missing values in ALL columns (instead of specific ones first)
print("\nMissing values in each column:")
print(df.isnull().sum())

# --- Clean up data ---

# If there is a column that looks like a date, convert it
date_col = None
for col in df.columns:
    if "date" in col.lower() or "time" in col.lower():
        date_col = col
        break

if date_col:
    df[date_col] = pd.to_datetime(df[date_col], errors='coerce')
    df["year"] = df[date_col].dt.year
    print(f"\n📅 Using '{date_col}' as the publication date column.")
else:
    print("\n⚠️ No date-like column found.")

# --- Analysis and Visualizations (safe version) ---

# Summary stats
print("\nBasic statistics of numerical columns:")
print(df.describe())

# Papers per year (if year exists)
if "year" in df.columns:
    year_counts = df["year"].value_counts().sort_index()
    print("\nNumber of papers per year:")
    print(year_counts)

    plt.plot(year_counts.index, year_counts.values, marker="o")
    plt.title("Publications by Year")
    plt.xlabel("Year")
    plt.ylabel("Number of Papers")
    plt.show()

# Top journals (if column exists)
for col in df.columns:
    if "journal" in col.lower():
        top_journals = df[col].value_counts().head(10)
        print(f"\nTop 10 journals from column '{col}':")
        print(top_journals)

        sns.barplot(x=top_journals.values, y=top_journals.index)
        plt.title("Top 10 Journals Publishing COVID-19 Papers")
        plt.xlabel("Number of Papers")
        plt.ylabel("Journal")
        plt.show()
        break
