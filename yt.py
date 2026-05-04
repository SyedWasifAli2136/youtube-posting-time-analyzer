import requests
import openai
import os
import json
from dotenv import load_dotenv
from datetime import datetime

# Load environment variables from .env
load_dotenv()

# Use environment variables for security
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

openai.api_key = OPENAI_API_KEY

# Get YouTube Video IDs from a Channel
def get_video_ids(channel_id, max_results=5):
    url = f"https://www.googleapis.com/youtube/v3/search?key={YOUTUBE_API_KEY}&channelId={channel_id}&part=id,snippet&order=date&maxResults={max_results}"
    response = requests.get(url).json()
    video_data = [
        {
            "videoId": item["id"]["videoId"],
            "publishedAt": item["snippet"]["publishedAt"]
        }
        for item in response.get("items", [])
        if "videoId" in item["id"]
    ]
    return video_data

# Get Video Engagement Data
def get_youtube_engagement(video_id):
    url = f"https://www.googleapis.com/youtube/v3/videos?part=statistics&id={video_id}&key={YOUTUBE_API_KEY}"
    response = requests.get(url).json()
    return response.get("items", [{}])[0].get("statistics", {})

# Channels to analyze
CHANNEL_IDS = [
    "UC3qK2UYYs6PwlhzlwzVQJPg",  # Finanzfluss
    "UC04KsGq3npibMCE9Td3mVDg",  # Cheddar
    "UCuUQY6K9mgt2xjehCLtmPgg",  # Graham Stephan
    "UCs--ejlVMYcMZF4tucS1HkA",  # Kyla Scanlon
    "UCvJJ_dzjViJCoLf5uKUTwoA",  # CNBC
    "UCYN3baREsIzCQe-Jz0vPiwQ",  # Financial Times
    "UC1Zr3rSgtXQVXj6G3o5uEVw",  # Dave Ramsey Show
    "UC1Jtk2F5ROBMpTL1_5JCXow",  # Andrei Jikh
    "UC4eYXhJI4-7wSWc8UNRwD4A",  # Bloomberg Quicktake
    "UCGp4u0WHLsK8OAxnvwiTyhA"   # The Plain Bagel
]

# Fetch Engagement Data for All Channels
engagement_data = {}
for channel_id in CHANNEL_IDS:
    video_data = get_video_ids(channel_id)
    for video in video_data:
        video_id = video["videoId"]
        published_at = video["publishedAt"]
        engagement = get_youtube_engagement(video_id)
        engagement_data[video_id] = {
            "publishedAt": published_at,
            "engagement": engagement
        }

# Prepare Data for OpenAI
prompt = f"""
Analyze the following YouTube engagement data from top business and finance channels to determine the best time to post videos for maximum reach and engagement:
{json.dumps(engagement_data, indent=2)}
Provide a short and precise recommendation.
"""

# Ask OpenAI for Best Posting Time
response = openai.ChatCompletion.create(
    model="gpt-4",
    messages=[
        {"role": "system", "content": "You are a social media engagement expert."},
        {"role": "user", "content": prompt}
    ]
)

# Print Recommended Posting Time
best_posting_time = response["choices"][0]["message"]["content"]
print("\n🚀 Best Posting Time Recommendation:\n", best_posting_time)