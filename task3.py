import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("Titanic.csv")
df["Sex"].value_counts().plot(kind="bar")
plt.title("Gender Count")
plt.show()
plt.plot(df["Age"])
plt.title("Age")
plt.show()
df["Pclass"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.show()
plt.scatter(df["Age"], df["Fare"])
plt.xlabel("Age")
plt.ylabel("Fare")
plt.show()
sns.heatmap(df.corr(numeric_only=True), annot=True)
plt.show()