import pandas as pd
import matplotlib.pyplot as plt 

# STEP 1: dataset ko hmne load kia 
df = pd.read_csv("C:/Users/satya/Downloads/Studentsperformance.csv")
print("Columns:", df.columns)
print(df.head())

# STEP 2: Create Average k liye  Column bnaaya 
df["Average"] = (df["math score"] + df["reading score"] + df["writing score"]) / 3

# STEP 3: Mean, Median, Mode
print("\n--- Central Tendency ---")
print("Mean:", df["Average"].mean())
print("Median:", df["Average"].median())
print("Mode:", df["Average"].mode()[0])

# STEP 4: Variance & Standard Deviation
print("\n--- Dispersion ---")
print("Variance:", df["Average"].var())
print("Standard Deviation:", df["Average"].std())

# STEP 5: students categorize kiye 
def categorize(marks):
    if marks >= 80:
        return "Fast Learner"
    elif marks >= 50:
        return "Mid Learner"
    else:
        return "Slow Learner"

df["Category"] = df["Average"].apply(categorize)

# STEP 6: Frequency nikaali 
print("\n--- Frequency Distribution ---")
print(df["Category"].value_counts())

# STEP 7: Correlation
print("\n--- Correlation ---")
print(df[["math score", "reading score", "writing score"]].corr())

# STEP 8: Covariance
print("\n--- Covariance ---")
print(df[["math score", "reading score", "writing score"]].cov())

# STEP 9: Visualization

# Bar Chart (Category)
df["Category"].value_counts().plot(kind='bar')
plt.title("Learner Distribution")
plt.xlabel("Category")
plt.ylabel("Count")
plt.show()

# Histogram (Average marks)
df["Average"].plot(kind='hist', bins=10)
plt.title("Average Marks Distribution")
plt.xlabel("Marks")
plt.show()

# Scatter Plot (Math vs Reading)
plt.scatter(df["math score"], df["reading score"])
plt.title("Math vs Reading")
plt.xlabel("Math Score")
plt.ylabel("Reading Score")
plt.show()