# YouTube Posting Time Analyzer

A GPT-4 powered tool that fetches real engagement data from YouTube channels via the **YouTube Data API v3** and analyzes it to recommend the optimal time to post videos for maximum reach and engagement.

---

## Features

- **Multi-Channel Analysis** — Fetches recent video stats from multiple YouTube channels simultaneously
- **Real Engagement Data** — Pulls views, likes, comments, and favorites per video via YouTube Data API
- **GPT-4 Recommendations** — Sends structured engagement data to GPT-4 for intelligent posting time analysis
- **Published Time Correlation** — Maps video publish timestamps against engagement to find peak windows
- **Modular Scripts** — Separate scripts for quick testing, single video stats, and full channel analysis
- **Extensible** — Facebook and Instagram integration ready (commented out, easy to enable)
- **Secure Config** — API keys loaded from `.env` file, never hardcoded

---

## Tech Stack

| Layer | Technology |
|---|---|
| Data Source | YouTube Data API v3 |
| AI Analysis | OpenAI GPT-4 |
| HTTP Client | Requests |
| Config | python-dotenv |

---

## Project Structure

```
youtube-posting-time-analyzer/
│
├── yt.py               # Full pipeline: multi-channel fetch + GPT-4 analysis (recommended)
├── main.py             # Single video engagement + GPT-4 best posting time
├── data_get.py         # Quick script to fetch raw stats for a single video ID
│
├── requirements.txt
├── .env.example        # Environment variable template
├── .gitignore
├── LICENSE
└── README.md
```

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/SyedWasifAli2136/youtube-posting-time-analyzer.git
cd youtube-posting-time-analyzer
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up API keys

```bash
cp .env.example .env
# Fill in your YouTube API key and OpenAI API key
```

#### Getting a YouTube Data API Key:
1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create a new project
3. Enable **YouTube Data API v3**
4. Create credentials → API Key
5. Copy key into `.env`

#### Getting an OpenAI API Key:
1. Go to [platform.openai.com](https://platform.openai.com/api-keys)
2. Create a new secret key
3. Copy key into `.env`

---

## Usage

### Option 1 — Full Multi-Channel Analysis (Recommended)

Analyzes recent videos from 10 top business/finance YouTube channels and asks GPT-4 for the best posting time.

```bash
python yt.py
```

Channels analyzed by default:
- Finanzfluss, Cheddar, Graham Stephan, Kyla Scanlon, CNBC
- Financial Times, Dave Ramsey Show, Andrei Jikh, Bloomberg Quicktake, The Plain Bagel

To analyze your own channels, edit `CHANNEL_IDS` in `yt.py`:
```python
CHANNEL_IDS = [
    "YOUR_CHANNEL_ID_HERE",
    ...
]
```

---

### Option 2 — Single Video Analysis

Fetches engagement for one video and asks GPT-4 for recommendations.

```bash
python main.py
```

Update the video ID in `main.py`:
```python
url = f"...id=YOUR_VIDEO_ID&key=..."
```

---

### Option 3 — Quick Stats Check

Fetch raw YouTube stats for any video ID instantly.

```bash
python data_get.py
```

Update `VIDEO_ID` in `data_get.py`:
```python
VIDEO_ID = "your_video_id_here"
```

---

## Analysis Flow

```
CHANNEL_IDS list
      │
      ▼
YouTube Data API v3
  └── /search  ──▶  Get latest video IDs + publish timestamps
  └── /videos  ──▶  Get statistics per video (views, likes, comments)
      │
      ▼
Structure engagement data as JSON
      │
      ▼
GPT-4 (gpt-4)
  System: "You are a social media engagement expert"
  User: engagement data + analysis request
      │
      ▼
Best Posting Time Recommendation (printed to console)
```

---

## Example Output

```
🚀 Best Posting Time Recommendation:

Based on the engagement data across 10 channels, videos published between
Tuesday–Thursday, 2:00 PM–5:00 PM EST consistently outperform others.
Peak engagement windows: Tuesday 3 PM and Thursday 4 PM EST.
Avoid posting on weekends — engagement drops ~40% on Saturday/Sunday.
```

---

## Extending to Facebook & Instagram

Facebook and Instagram integrations are already stubbed out in `main.py`. To enable:

1. Get a Facebook Graph API token from [developers.facebook.com](https://developers.facebook.com)
2. Add `FACEBOOK_ACCESS_TOKEN` to your `.env`
3. Uncomment the Facebook/Instagram sections in `main.py`

---

## License

MIT License — see [LICENSE](LICENSE) for details.

---

*Built by [Syed Wasif Ali](https://github.com/SyedWasifAli2136) · AI Engineer*
