import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ---------- INPUT ----------
n = int(input("Enter number of students: "))

data = {
    "Name": [],
    "Maths": [],
    "Science": [],
    "English": []
}

for i in range(n):
    print(f"\nEnter details for Student {i+1}")
    name = input("Name: ")

    maths = int(input("Maths marks: "))
    science = int(input("Science marks: "))
    english = int(input("English marks: "))

    data["Name"].append(name)
    data["Maths"].append(maths)
    data["Science"].append(science)
    data["English"].append(english)

# ---------- DATAFRAME ----------
df = pd.DataFrame(data)

# ---------- CALCULATIONS ----------
df["Average"] = df[["Maths", "Science", "English"]].mean(axis=1)
df["Percentage"] = df["Average"]
df["Result"] = np.where(df["Percentage"] >= 40, "Pass", "Fail")

# ---------- GRADE SYSTEM ----------
def get_grade(p):
    if p >= 75:
        return "A"
    elif p >= 60:
        return "B"
    elif p >= 50:
        return "C"
    elif p >= 40:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(get_grade)

# ---------- OUTPUT ----------
print("\nStudent Performance Data\n")
print(df)

# ---------- SUBJECT-WISE ANALYSIS ----------
print("\nSubject-wise Average Marks")
print("Maths:", df["Maths"].mean())
print("Science:", df["Science"].mean())
print("English:", df["English"].mean())

# ---------- TOPPER & LOWEST ----------
topper = df.loc[df["Percentage"].idxmax()]
lowest = df.loc[df["Percentage"].idxmin()]

print("\nTop Performer")
print(topper[["Name", "Percentage", "Grade"]])

print("\nLowest Performer")
print(lowest[["Name", "Percentage", "Grade"]])

# ---------- SAVE TO CSV ----------
df.to_csv("student_analysis.csv", index=False)
print("\nData saved to student_analysis.csv")

# ---------- VISUALIZATIONS ----------
# Student performance bar chart
plt.figure()
plt.bar(df["Name"], df["Percentage"])
plt.xlabel("Student Name")
plt.ylabel("Percentage")
plt.title("Student Performance Analysis")
plt.show()

# Pass/Fail distribution
df["Result"].value_counts().plot(kind="bar", title="Pass/Fail Distribution")
plt.show()

# Grade distribution
df["Grade"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Grade Distribution")
plt.show()

