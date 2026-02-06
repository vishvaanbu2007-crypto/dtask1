import pandas as pd
import matplotlib.pyplot as plt

matches = pd.read_csv("matches.csv")
deliveries = pd.read_csv("deliveries.csv")

print("1.")
print(len(matches[matches["season"] == 2008]))

print("\n2.")
city_counts = matches["city"].value_counts()
print(city_counts.idxmax())
print(city_counts.idxmin())

print("\n3.")
print(matches["city"].value_counts())

print("\n4.")
print(matches.groupby(["toss_winner", "toss_decision"]).size())

print("\n5.")
print(matches["result"].value_counts())

print("\n6.")
print(matches[matches["result"] == "tie"][["team1", "team2"]])

print("\n7.")
run_wins = matches[matches["win_by_runs"] > 0]
print(run_wins.loc[run_wins["win_by_runs"].idxmax()]["winner"])
print(run_wins.loc[run_wins["win_by_runs"].idxmin()]["winner"])

print("\n8.")
print(matches["win_by_runs"].mean())
print(matches["win_by_runs"].median())
print(matches["win_by_runs"].std())

print("\n9.")
print(run_wins.loc[run_wins["win_by_runs"].idxmax()]["venue"])
print(run_wins.loc[run_wins["win_by_runs"].idxmin()]["venue"])

print("\n10.")
pom = matches["player_of_match"].value_counts()
print(pom[pom > 3])

print("\n11.")
print(deliveries[deliveries["batsman_runs"] == 6])

match_runs = deliveries.groupby("match_id")["total_runs"].sum()
matches["total_runs"] = matches["id"].map(match_runs)

print("\n12.")
print(matches.groupby("venue")["total_runs"].mean())

print("\n13.")
umpires = pd.concat([matches["umpire1"], matches["umpire2"]])
print(umpires.value_counts().idxmax())

print("\n14.")
print(matches["season"].value_counts().sort_index())

print("\n15.")
print(matches.groupby("season")["total_runs"].sum())

print("\n16.")
print(deliveries.groupby("batsman")["batsman_runs"].sum().sort_values(ascending=False).head(10))

print("\n17.")
wickets = deliveries[deliveries["player_dismissed"].notna()]
print(wickets["bowler"].value_counts())

print("\n18.")
runs = deliveries.groupby("batsman")["batsman_runs"].sum()
outs = deliveries[deliveries["player_dismissed"].notna()].groupby("player_dismissed").size()
avg = (runs / outs).dropna().sort_values(ascending=False)
print(avg.head(10))

print("\n19.")
pd.crosstab(matches["season"], matches["toss_decision"]).plot(kind="bar")
plt.show()

print("\n20.")
played = pd.concat([matches["team1"], matches["team2"]]).value_counts()
wins = matches["winner"].value_counts()
win_rate = (wins / played) * 100
df = pd.DataFrame({"Matches": played, "Wins": wins, "Win Rate": win_rate})
df.plot(kind="bar")
plt.show()