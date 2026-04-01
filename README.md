# bing-wallpaper

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)

- Automatically fetches Bing homepage wallpapers daily
- Saves images and metadata, archived by date
- Provides a CLI to list collected wallpapers and perform one-off fetches

**Why this project**
- Bing publishes a new global landscape wallpaper every day, and the official API only exposes the last week.
- This project runs a lightweight background job to fetch daily and archive locally, building a browsable wallpaper library with descriptive metadata.

**Features**
- Fetches up to the latest 8 wallpapers daily
- Saves images under date-based directories: `data/wallpapers/YYYY-MM-DD/wallpaper.jpg`
- Persists metadata to `data/metadata.json` (title, description, copyright, download time, etc.)
- Skips already-collected dates to avoid duplicate downloads
- CLI options:
  - `--run-once` Run a single fetch and exit
  - `--list` List a summary of collected wallpapers

## Quick Start
### Requirements
- Python 3.9+ recommended (compatible with modern asyncio/http clients)

### Installation

```bash
git clone <your-repo-url>
cd bing-wallpaper
python -m venv .venv
source .venv/bin/activate    # On Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
```

### Run

```bash
# Daemon mode: start, fetch once, then run daily at a fixed time
python main.py

# Run once and exit
python main.py --run-once

# List collected wallpapers
python main.py --list
```

## Project Structure
```
bing-wallpaper/
├── src/
│   ├── config.py        # Paths, schedule time, Bing API endpoints
│   ├── crawler.py       # Calls Bing API, parses data, downloads images
│   ├── scheduler.py     # APScheduler cron job driving daily fetches
│   ├── storage.py       # Metadata management and image save path generation
│   └── models.py        # Data models for wallpapers and location info
├── data/
│   ├── metadata.json    # Structured info of collected wallpapers
│   └── wallpapers/
│       └── YYYY-MM-DD/
│           └── wallpaper.jpg
├── logs/
│   └── app.log          # Runtime logs
├── main.py              # CLI entry point
└── requirements.txt
```

## Usage Notes
- On first run, the app automatically creates `data/` and `logs/` directories.
- Default daily run time is 08:00 (see `SCHEDULE_HOUR`/`SCHEDULE_MINUTE` in [config.py](file:///Users/taichilei/Documents/Projects/bing-wallpaper/src/config.py)).
- On startup, the app performs an initial fetch, then enters daemon mode waiting for the scheduled task.
- Logs are written to `logs/app.log` and also streamed to the terminal.

## Metadata Example
Each record in `data/metadata.json` includes date, title, description, copyright, local image path, etc.:

```json
{
  "2026-02-20": {
    "date": "2026-02-20",
    "title": "Example Title",
    "description": "Example copyright description",
    "image_url": "https://cn.bing.com/th?id=OHR.Example.jpg",
    "copyright": "© Example",
    "local_path": "data/wallpapers/2026-02-20/wallpaper.jpg",
    "location": {
      "type": "Feature",
      "geometry": null,
      "properties": {
        "raw_text": "© Example",
        "parsed": false
      }
    },
    "created_at": "2026-02-20T08:00:00.000000"
  }
}
```

## Configuration & Customization
- Change the daily run time: edit `SCHEDULE_HOUR`/`SCHEDULE_MINUTE` in [config.py](file:///Users/taichilei/Documents/Projects/bing-wallpaper/src/config.py).
- To adjust the number of fetched wallpapers (default 8), tweak the parameter in `fetch_and_save_wallpapers` within [scheduler.py](file:///Users/taichilei/Documents/Projects/bing-wallpaper/src/scheduler.py).
- The app uses Bing China endpoints and image base URL by default (`https://cn.bing.com`); you can modify them in [config.py](file:///Users/taichilei/Documents/Projects/bing-wallpaper/src/config.py).

## Docker Deployment

### Quick Start

```bash
# Start the container
docker-compose up -d

# View logs
docker-compose logs -f

# Stop the container
docker-compose down
```

### One-time Fetch

```bash
docker-compose run --rm bing-wallpaper python main.py --run-once
```

### List Wallpapers

```bash
docker-compose run --rm bing-wallpaper python main.py --list
```

Data and logs are persisted to `./data` and `./logs` on your host machine.

## FAQ
- Duplicate downloads: dates already present are automatically skipped to prevent redundancy.
- Network timeouts: both API calls and image downloads use reasonable timeouts and write logs for observability.
- Directory permissions: ensure write permissions for `data/` and `logs/`.

## License
This project is licensed under the MIT License. See [LICENSE](file:///Users/taichilei/Documents/Projects/bing-wallpaper/LICENSE).
