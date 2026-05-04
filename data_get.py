import requests

API_KEY = "YOUR_YOUTUBE_API_KEY_HERE"
VIDEO_ID = "iOdFUJiB0Zc&t=659s"  # Replace with any video ID

url = f"https://www.googleapis.com/youtube/v3/videos?part=statistics&id={VIDEO_ID}&key={API_KEY}"
response = requests.get(url)
data = response.json()

print(data)  # Prints video statistics
