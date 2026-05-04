#Basic Script for Finding the Best Posting Time

import requests
import openai
import json
from datetime import datetime

# 🔹 Replace with your API keys
YOUTUBE_API_KEY = "YOUR_YOUTUBE_API_KEY_HERE"
# FACEBOOK_ACCESS_TOKEN = "YOUR_FACEBOOK_ACCESS_TOKEN"
OPENAI_API_KEY = "YOUR_OPENAI_API_KEY_HERE"

# 🔹 Set OpenAI API Key
openai.api_key = OPENAI_API_KEY

# 🔹 Fetch YouTube Engagement Data
def get_youtube_engagement():
    url = f"https://www.googleapis.com/youtube/v3/videos?part=statistics&id=YOUR_VIDEO_ID&key={YOUTUBE_API_KEY}"
    response = requests.get(url).json()
    return response

# # 🔹 Fetch Facebook Engagement Data
# def get_facebook_engagement():
#     url = f"https://graph.facebook.com/v19.0/me/insights"
#     params = {
#         "metric": "page_engaged_users",
#         "period": "day",
#         "access_token": FACEBOOK_ACCESS_TOKEN
#     }
#     response = requests.get(url, params=params).json()
#     return response

# # 🔹 Fetch Instagram Engagement Data
# def get_instagram_engagement():
#     url = f"https://graph.facebook.com/v19.0/me/insights"
#     params = {
#         "metric": "impressions,reach,engagement",
#         "period": "day",
#         "access_token": FACEBOOK_ACCESS_TOKEN
#     }
#     response = requests.get(url, params=params).json()
#     return response

# 🔹 Collect Data from APIs
youtube_data = get_youtube_engagement()
# facebook_data = get_facebook_engagement()
# instagram_data = get_instagram_engagement()

# 🔹 Prepare Data for OpenAI
engagement_data = {
    "youtube": youtube_data,
    # "facebook": facebook_data,
    # "instagram": instagram_data
}

# 🔹 Ask OpenAI to Analyze Best Posting Time
prompt = f"""
Based on this engagement data from YouTube, Facebook, and Instagram:
{json.dumps(engagement_data, indent=2)}

Analyze the data and suggest the best time slots to post videos for maximum reach and engagement.
"""

response = openai.ChatCompletion.create(
    model="gpt-4",
    messages=[{"role": "system", "content": "You are a social media engagement expert."},
              {"role": "user", "content": prompt}]
)

# 🔹 Print Recommended Posting Time
best_posting_time = response["choices"][0]["message"]["content"]
print("\n🚀 Best Posting Time Recommendation:\n", best_posting_time)
