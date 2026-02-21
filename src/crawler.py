import httpx
import logging
from datetime import datetime
from typing import List

from .config import BING_API_URL, BING_IMAGE_BASE_URL
from .models import Wallpaper, Location, LocationProperties

logger = logging.getLogger(__name__)


async def fetch_bing_wallpapers(count: int = 8) -> List[Wallpaper]:
    params = {
        "format": "js",
        "idx": 0,
        "n": count,
        "mkt": "zh-CN"
    }

    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            response = await client.get(BING_API_URL, params=params)
            response.raise_for_status()
            data = response.json()

            wallpapers = []
            for item in data.get("images", []):
                wallpaper = parse_wallpaper_item(item)
                if wallpaper:
                    wallpapers.append(wallpaper)

            logger.info(f"成功获取 {len(wallpapers)} 张壁纸信息")
            return wallpapers

        except Exception as e:
            logger.error(f"获取必应壁纸失败: {e}")
            raise


def parse_wallpaper_item(item: dict) -> Wallpaper:
    url_path = item.get("url", "")
    image_url = BING_IMAGE_BASE_URL + url_path

    end_date_str = item.get("enddate", "")
    if end_date_str and len(end_date_str) == 8:
        date_str = f"{end_date_str[:4]}-{end_date_str[4:6]}-{end_date_str[6:8]}"
    else:
        date_str = datetime.now().strftime("%Y-%m-%d")

    title = item.get("title", "")
    copyright_text = item.get("copyright", "")

    location = parse_location_from_copyright(copyright_text)

    return Wallpaper(
        date=date_str,
        title=title,
        description=copyright_text,
        image_url=image_url,
        copyright=copyright_text,
        location=location
    )


def parse_location_from_copyright(copyright_text: str) -> Location:
    properties = LocationProperties(
        raw_text=copyright_text,
        parsed=False
    )

    return Location(
        type="Feature",
        geometry=None,
        properties=properties
    )


async def download_image(url: str, save_path: str) -> bool:
    try:
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.get(url)
            response.raise_for_status()

            with open(save_path, "wb") as f:
                f.write(response.content)

            logger.info(f"图片下载成功: {save_path}")
            return True

    except Exception as e:
        logger.error(f"图片下载失败 {url}: {e}")
        return False
