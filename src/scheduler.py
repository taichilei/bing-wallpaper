import logging
import asyncio
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger

from .config import SCHEDULE_HOUR, SCHEDULE_MINUTE
from .crawler import fetch_bing_wallpapers, download_image
from .storage import metadata_manager, get_wallpaper_path

logger = logging.getLogger(__name__)


async def fetch_and_save_wallpapers():
    logger.info("开始执行壁纸抓取任务...")

    try:
        wallpapers = await fetch_bing_wallpapers(count=8)

        for wallpaper in wallpapers:
            if metadata_manager.has_date(wallpaper.date):
                logger.debug(f"日期 {wallpaper.date} 已存在，跳过")
                continue

            save_path = get_wallpaper_path(wallpaper.date)
            success = await download_image(wallpaper.image_url, str(save_path))

            if success:
                wallpaper.local_path = str(save_path)
                metadata_manager.add_wallpaper(wallpaper)
                logger.info(f"已保存壁纸: {wallpaper.date} - {wallpaper.title}")

        logger.info("壁纸抓取任务完成")

    except Exception as e:
        logger.error(f"壁纸抓取任务失败: {e}", exc_info=True)


def start_scheduler():
    scheduler = AsyncIOScheduler()

    scheduler.add_job(
        fetch_and_save_wallpapers,
        trigger=CronTrigger(hour=SCHEDULE_HOUR, minute=SCHEDULE_MINUTE),
        id="daily_wallpaper_fetch",
        name="每日壁纸抓取",
        replace_existing=True
    )

    scheduler.start()
    logger.info(f"调度器已启动，每天 {SCHEDULE_HOUR:02d}:{SCHEDULE_MINUTE:02d} 执行")

    return scheduler
