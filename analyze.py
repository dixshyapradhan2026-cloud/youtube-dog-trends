import pandas as pd
import sqlite3

conn = sqlite3.connect('dog_youtube.db')

df = pd.read_sql("SELECT * FROM videos", conn)

#print(df)

print("\n--- TOP 5 MOST VIEWED ---")
top5 = df.nlargest(5, 'views')[['title', 'views']] #pandas way of getting top 5 by views and we are only show these two columns
print(top5.to_string()) #prints without cutting off long titles

print("\n--- AVERAGE VIEWS ---")
avg_views = df['views'].mean()
print(f"Average views: {round(avg_views, 0)}")

print("\n--- TOP 3 CHANNELS ---")
top_channels = df.groupby('channel')['views'].sum().nlargest(3)
print(top_channels.to_string())
conn.close()