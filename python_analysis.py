import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_excel("College_Database.xlsx")

# Basic Data Exploration
df.info()
df.describe()
print(df.head())
print(df.shape)
df.isnull().sum()

# Data Cleaning
df = df.drop_duplicates()
df.fillna("Not Available", inplace=True)

# Save Cleaned Dataset
df.to_excel("Cleaned_College_Database.xlsx", index=False)

# Total Colleges
print("Total Colleges:", len(df))

# State-wise Analysis
state_count = df['State'].value_counts()
print(state_count)

# Government vs Private Analysis
type_count = df['Government/Private'].value_counts()
print(type_count)

# NAAC Grade Analysis
naac = df['NAAC Grade'].value_counts()
print(naac)

# Top 5 States
top_states = df['State'].value_counts().head(5)
print(top_states)

# Top 10 Cities
top_cities = df['City'].value_counts().head(10)
print(top_cities)

# Courses Analysis
course_analysis = df['Courses Offered'].value_counts()
print(course_analysis.head(10))

# State-wise Colleges Visualization
state_count.plot(kind='bar')
plt.title("State-wise Colleges")
plt.xlabel("State")
plt.ylabel("Number of Colleges")
plt.show()

# Government vs Private Visualization
type_count.plot(
    kind='pie',
    autopct='%1.1f%%'
)
plt.title("Government vs Private")
plt.show()

# Student Strength Distribution
df['Student Strength'].hist()
plt.title("Student Strength Distribution")
plt.xlabel("Students")
plt.ylabel("Frequency")
plt.show()

# Student Strength Statistics
print(df['Student Strength'].mean())
print(df['Student Strength'].median())
print(df['Student Strength'].mode())
print(df['Student Strength'].max())
print(df['Student Strength'].min())

# Placement Analysis
df['Placement %'] = df['Placement Statistics'].str.extract(
    r'(\d+)'
).astype(float)

correlation = df[['Student Strength', 'Placement %']].corr()
print(correlation)

# Website Availability
df['Website URL'].notnull().sum()

# Top 10 Colleges Based on Placement
top10_colleges = df.assign(
    Placement_Statistics=pd.to_numeric(
        df['Placement Statistics'].astype(str).str.replace('%', ''),
        errors='coerce'
    )
).nlargest(10, 'Placement_Statistics')[[
    'College Name',
    'Placement_Statistics'
]]

print(top10_colleges)
