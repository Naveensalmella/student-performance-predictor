import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data.csv")

plt.figure()
plt.scatter(df["hours"], df["marks"])
plt.xlabel("Hours Studied")
plt.ylabel("Marks")
plt.title("Hours vs Marks")
plt.show()

plt.figure()
plt.scatter(df["attendance"], df["marks"])
plt.xlabel("Attendance (%)")
plt.ylabel("Marks")
plt.title("Attendance vs Marks")
plt.show()

plt.figure()
plt.scatter(df["sleep"], df["marks"])
plt.xlabel("Hours of Sleep")
plt.ylabel("Marks")
plt.title("Sleep vs Marks")
plt.show()