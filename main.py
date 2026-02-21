#!/usr/bin/env python3
import argparse
import asyncio
import logging
import sys
from pathlib import Path

from src.config import LOGS_DIR
from src.scheduler import start_scheduler, fetch_and_save_wallpapers
from src.storage import metadata_manager


def setup_logging():
    log_file = LOGS_DIR / "app.log"

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler(log_file, encoding="utf-8"),
            logging.StreamHandler(sys.stdout)
        ]
    )


def list_wallpapers():
    dates = metadata_manager.get_all_dates()
    if not dates:
        print("暂无壁纸数据")
        return

    print(f"共收集 {len(dates)} 张壁纸:\n")
    for date_str in dates:
        wp = metadata_manager.get_wallpaper(date_str)
        if wp:
            print(f"[{wp.date}] {wp.title}")
            print(f"    {wp.description}\n")


async def main():
    parser = argparse.ArgumentParser(description="必应壁纸收集器")
    parser.add_argument(
        "--run-once",
        action="store_true",
        help="立即执行一次抓取任务后退出"
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="列出已收集的壁纸"
    )

    args = parser.parse_args()

    setup_logging()
    logger = logging.getLogger(__name__)

    if args.list:
        list_wallpapers()
        return

    if args.run_once:
        logger.info("执行单次抓取任务...")
        await fetch_and_save_wallpapers()
        logger.info("任务完成")
        return

    logger.info("必应壁纸收集器启动")
    scheduler = start_scheduler()

    await fetch_and_save_wallpapers()

    try:
        while True:
            await asyncio.sleep(1)
    except (KeyboardInterrupt, SystemExit):
        logger.info("正在关闭...")
        scheduler.shutdown()


if __name__ == "__main__":
    asyncio.run(main())
