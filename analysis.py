import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("students.csv")

df["Total"] = df[["maths","physics","chemistry","english"]].sum(axis=1)
df["Percentage"] = df["Total"] / 4


print("Full Data:\n", df)


topper = df.loc[df["Total"].idxmax()]
print("\nTopper:\n", topper)

print("\nAverage Marks:\n", df.mean(numeric_only=True))

df.plot(x="name", y=["maths","physics","chemistry","english"], kind="bar")
plt.title("Student Marks Analysis")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()