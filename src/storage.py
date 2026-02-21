import json
import logging
from pathlib import Path
from typing import Dict, List, Optional

from .config import METADATA_FILE, WALLPAPERS_DIR
from .models import Wallpaper

logger = logging.getLogger(__name__)


class MetadataManager:
    def __init__(self):
        self.metadata_file = Path(METADATA_FILE)
        self._data: Dict[str, dict] = {}
        self._load()

    def _load(self):
        if self.metadata_file.exists():
            try:
                with open(self.metadata_file, "r", encoding="utf-8") as f:
                    self._data = json.load(f)
                logger.info(f"已加载 {len(self._data)} 条元数据")
            except Exception as e:
                logger.error(f"加载元数据失败: {e}")
                self._data = {}

    def _save(self):
        try:
            with open(self.metadata_file, "w", encoding="utf-8") as f:
                json.dump(self._data, f, ensure_ascii=False, indent=2)
            logger.debug("元数据已保存")
        except Exception as e:
            logger.error(f"保存元数据失败: {e}")

    def has_date(self, date_str: str) -> bool:
        return date_str in self._data

    def add_wallpaper(self, wallpaper: Wallpaper):
        self._data[wallpaper.date] = wallpaper.to_dict()
        self._save()

    def get_wallpaper(self, date_str: str) -> Optional[Wallpaper]:
        data = self._data.get(date_str)
        if data:
            return Wallpaper.from_dict(data)
        return None

    def get_all_wallpapers(self) -> List[Wallpaper]:
        return [Wallpaper.from_dict(d) for d in self._data.values()]

    def get_all_dates(self) -> List[str]:
        return sorted(self._data.keys(), reverse=True)


def get_wallpaper_dir(date_str: str) -> Path:
    dir_path = WALLPAPERS_DIR / date_str
    dir_path.mkdir(parents=True, exist_ok=True)
    return dir_path


def get_wallpaper_path(date_str: str, extension: str = "jpg") -> Path:
    dir_path = get_wallpaper_dir(date_str)
    return dir_path / f"wallpaper.{extension}"


metadata_manager = MetadataManager()
