import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/movies.csv")
print(df)

avg_rating_by_genre = df.groupby("Genre")["Rating"].mean()
print(avg_rating_by_genre)

tpmovie = df.loc[df["Rating"].idxmax()]
print(tpmovie)

# ✅ Correct plot
avg_rating_by_genre.plot(kind="bar")
plt.xlabel("Genre")
plt.ylabel("Average Rating")
plt.title("Average Movie Rating by Genre")
plt.show()