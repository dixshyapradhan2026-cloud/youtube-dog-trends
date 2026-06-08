import pandas as pd
import sqlite3

conn = sqlite3.connect('dog_youtube.db')

df = pd.read_sql("SELECT * FROM videos", conn)

#print(df)

print("\n--- TOP 5 MOST VIEWED ---")
top5 = df.nlargest(5, 'views')[['title', 'views']] #pandas way of getting top 5 by views and we are only show these two columns
print(top5.to_string()) #prints without cutting off long titles

print("\n--- AVERAGE VIEWS ---")
avg_views = df['views'].mean() #average of the views column.
print(f"Average views: {round(avg_views, 0)}") #Rounds to 0 decimal places so it looks clean

print("\n--- TOP 3 CHANNELS ---")
top_channels = df.groupby('channel')['views'].sum().nlargest(3) #Groups by channel, then adds up ALL views per channel.
print(top_channels.to_string()) # Prints without cutting off long channel names #top 3 results by .nlargest(3)


from datetime import date

print("\n--- VIEWS PER DAY (TOP 5) ---")
#df['published_date'] = pd.to_datetime(df['published_date']) #converts date text to a real date pandas understands
# df['days_since_publish'] = (pd.Timestamp.today() - df['published_date']).dt.days.clip(lower=1) #making sure the minimum value is 1 instead of 0 — so we never divide by zero!
# df['days_since_publish'] = (pd.Timestamp.today() - df['published_date']).dt.days #how many days old the video is
# df['views_per_day'] = (df['views'] / df['days_since_publish']).round(0) #views divided by days = daily growth rate

df['published_date'] = pd.to_datetime(df['published_date']) #converts date text to a real date pandas understands
df['days_since_publish'] = (pd.Timestamp.today() - df['published_date']).dt.days
df['days_since_publish'] = df['days_since_publish'].apply(lambda x: max(x, 1)) # goes through each value and replaces anything less than 1 with 1
df['views_per_day'] = (df['views'] / df['days_since_publish']).round(0) #views divided by days = daily growth rate
top_vpd = df.nlargest(5, 'views_per_day')[['title', 'views_per_day', 'days_since_publish']]
print(top_vpd.to_string())

conn.close()