import pandas as pd

matches = pd.read_csv("matches.csv")
print(len(matches[matches["season"] == 2008]))