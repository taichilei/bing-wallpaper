# bing-wallpaper

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)

- 每日自动抓取必应（Bing）首页壁纸
- 保存图片与元数据，按日期归档
- 支持命令行列出已收集壁纸，及单次抓取

**为什么做这个项目**
- 必应每天更新一张全球风景壁纸，官方接口仅能获取最近一周。
- 本项目提供一个轻量后台任务，每日定时抓取并本地归档，形成可浏览的壁纸库与描述信息。

**功能特性**
- 每天在固定时间自动抓取最近 8 张壁纸信息与图片
- 按日期分目录保存：data/wallpapers/YYYY-MM-DD/wallpaper.jpg
- 元数据持久化到 data/metadata.json（标题、描述、版权、下载时间等）
- 已收集日期自动跳过，避免重复下载
- 命令行支持：
  - --run-once 立即执行一次抓取
  - --list 列出已收集壁纸概览

## 快速开始
### 环境要求
- 建议安装 Python 3.9+（兼容现代 asyncio/http 客户端）

### 安装
```bash
git clone <你的仓库地址>
cd bing-wallpaper
python -m venv .venv
source .venv/bin/activate    # Windows 使用 .venv\\Scripts\\activate
pip install -r requirements.txt
```

### 运行
```bash
# 常驻运行：启动后先抓取一次，再按每天固定时间执行
python main.py

# 只执行一次后退出
python main.py --run-once

# 列出已收集的壁纸信息
python main.py --list
```

## 目录结构
```
bing-wallpaper/
├── src/
│   ├── config.py        # 路径与调度时间、Bing接口地址等配置
│   ├── crawler.py       # 调用 Bing 接口，解析数据并下载图片
│   ├── scheduler.py     # APScheduler 定时任务，驱动每日抓取
│   ├── storage.py       # 元数据管理与图片保存路径生成
│   └── models.py        # 壁纸与地理位置等数据模型
├── data/
│   ├── metadata.json    # 已收集壁纸的结构化信息
│   └── wallpapers/
│       └── YYYY-MM-DD/
│           └── wallpaper.jpg
├── logs/
│   └── app.log          # 运行日志
├── main.py              # 程序入口（命令行）
└── requirements.txt
```

## 使用说明
- 首次运行会自动创建 data/、logs/ 等目录。
- 默认每日执行时间为 08:00（见 src/config.py 的 SCHEDULE_HOUR/MINUTE）。
- 程序启动时会先执行一次抓取，然后进入常驻模式等待定时任务。
- 运行日志写入 logs/app.log，并同步输出到终端。

## 元数据示例
data/metadata.json 中每条记录包含日期、标题、描述、版权、图片本地路径等信息：
```json
{
  "2026-02-20": {
    "date": "2026-02-20",
    "title": "示例标题",
    "description": "示例版权描述",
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

## 配置与自定义
- 修改每日执行时间：编辑 src/config.py 中的 SCHEDULE_HOUR/SCHEDULE_MINUTE。
- 若需调整抓取张数（默认 8），编辑 src/scheduler.py 内 fetch_and_save_wallpapers 的参数。
- 默认使用 Bing 中国站接口与图片前缀（https://cn.bing.com），可在 src/config.py 调整。

## Docker 部署

### 快速开始

```bash
# 启动容器
docker-compose up -d

# 查看日志
docker-compose logs -f

# 停止容器
docker-compose down
```

### 单次抓取

```bash
docker-compose run --rm bing-wallpaper python main.py --run-once
```

### 列出壁纸

```bash
docker-compose run --rm bing-wallpaper python main.py --list
```

数据和日志会持久化到宿主机的 `./data` 和 `./logs` 目录。

## 常见问题
- 重复下载：已存在同日期记录时自动跳过，避免冗余。
- 网络超时：下载与接口调用均设置了合理超时并写入日志，确保可观测性。
- 目录权限：确保对项目 data/ 与 logs/ 目录有写权限。

## 许可
本项目使用 MIT License，详见 LICENSE。
