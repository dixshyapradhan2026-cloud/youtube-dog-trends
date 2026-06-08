import os
from dotenv import load_dotenv
from googleapiclient.discovery import build
import html
import sqlite3
from datetime import date

#import json  ##to see the what kind of data do API has
#print(json.dumps(response['items'][0], indent=2))

load_dotenv() #reads.env file (API KEY FILE)

api_key = os.getenv('YOUTUBE_API_KEY') #grabs the API key from it
#print(api_key)  #just to confirm it's loading correctly

youtube = build('youtube', 'v3', developerKey=api_key)

request = youtube.search().list(
    q='dog',
    part='snippet',
    maxResults=50,
    type='video'
)

response = request.execute()

video_ids = [item['id']['videoId'] for item in response['items']] #collects all 50 video IDs into a list

#makes ONE API call to get statistics for all 20 videos at once
stats_request = youtube.videos().list(
    part='statistics',
    id=','.join(video_ids)
)

stats_response = stats_request.execute()

# for i, item in enumerate(response['items']): # enumerate gives both the index i and the item
#     title = html.unescape(item['snippet']['title'])
#     video_id = item['id']['videoId']
#     channel = item['snippet']['channelTitle']
#     published = item['snippet']['publishedAt'][:10]
#     views = stats_response['items'][i]['statistics'].get('viewCount', 0) 
#     #matches each video with its stats and gets view count, defaults to 0 if missing

conn = sqlite3.connect('dog_youtube.db')
cursor = conn.cursor()

for i, item in enumerate(response['items']):
    title = html.unescape(item['snippet']['title'])
    video_id = item['id']['videoId']
    channel = item['snippet']['channelTitle']
    published = item['snippet']['publishedAt'][:10]
    views = stats_response['items'][i]['statistics'].get('viewCount', 0)
    likes = stats_response['items'][i]['statistics'].get('likeCount', 0)
    fetched = str(date.today()) #today's date, so we know when we fetched this data   
    
    
    cursor.execute('''
        INSERT OR IGNORE INTO videos  
        (video_id, title, channel, published_date, views, likes, fetched_date) 
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''',(video_id, title, channel, published, views, likes, fetched)) #skips duplicates automatically

conn.commit()
conn.close()
print("Data saved!")
# print(f"Title: {title}")
# print(f"Channel: {channel}")
# print(f"Published: {published}")
# print(f"Views: {views}")
# print('---')