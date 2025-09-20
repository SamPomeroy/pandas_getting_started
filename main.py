from io import StringIO
import pandas as pd

print("### Series basics")
s = pd.Series([1, 3, 5, 7], index=["a", "b", "c", "d"])
print(s)
print("s['b'] ->", s['b'])
print()

print("### DataFrame basics")
data = {
    "name": ["Alice", "Bob", "Charlie", "Dana", "Eve"],
    "team": ["red", "blue", "red", "blue", "red"],
    "age": [25, 31, 35, 29, 40],
    "score": [88, 92, 85, 90, 95],
}
df = pd.DataFrame(data)
print(df)
print()

print("### Selection by label/boolean mask")
print("df.loc[0:2, ['name','score']]\n", df.loc[0:2, ['name','score']])
print("df[df['team']=='red']\n", df[df['team']=='red'])
print()

print("### Describe / summary stats")
print(df.describe(numeric_only=True))
print()

print("### GroupBy + aggregate")
grouped = df.groupby('team')['score'].mean()
print("Mean score by team:\n", grouped)
print()

print("### Reading CSV (from string for demo)")
csv_text = """name,team,age,score
Frank,blue,28,84
Grace,red,33,91
Hank,blue,26,79
"""
df2 = pd.read_csv(StringIO(csv_text))
print(df2)
print("Combined:")
combined = pd.concat([df, df2], ignore_index=True)
print(combined.tail(3))
print()

print("### Writing to CSV")
combined.to_csv("combined_output.csv", index=False)
print("Wrote combined_output.csv")