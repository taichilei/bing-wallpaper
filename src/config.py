import os
from pathlib import Path


BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
WALLPAPERS_DIR = DATA_DIR / "wallpapers"
LOGS_DIR = BASE_DIR / "logs"
METADATA_FILE = DATA_DIR / "metadata.json"

BING_API_URL = "https://cn.bing.com/HPImageArchive.aspx"
BING_IMAGE_BASE_URL = "https://cn.bing.com"

SCHEDULE_HOUR = 8
SCHEDULE_MINUTE = 0

for dir_path in [DATA_DIR, WALLPAPERS_DIR, LOGS_DIR]:
    dir_path.mkdir(parents=True, exist_ok=True)
