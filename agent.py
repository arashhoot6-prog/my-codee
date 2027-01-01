import os
import sys

from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

OUTPUT_FILE = "prompt_for_claude.txt"


def get_trending_videos(api_key, region_code="US", max_results=5):
    youtube = build("youtube", "v3", developerKey=api_key)
    response = youtube.videos().list(
        part="snippet,statistics",
        chart="mostPopular",
        regionCode=region_code,
        maxResults=max_results,
    ).execute()

    videos = []
    for item in response.get("items", []):
        videos.append({
            "title": item["snippet"]["title"],
            "url": f"https://www.youtube.com/watch?v={item['id']}",
            "views": item.get("statistics", {}).get("viewCount"),
            "description": item["snippet"].get("description", ""),
        })
    return videos


def save_script_prompt(video):
    prompt = f"""تو یک کارگردان انیمیشن هستی.
از موضوع این ویدیوی پربازدید یوتیوب فقط الهام بگیر.
خود ویدیو را ندیده‌ای، پس درباره محتوای آن چیزی از خودت نساز.

عنوان: {video['title']}
لینک: {video['url']}
توضیحات: {video['description']}

۱. موضوع ویدیو را بر اساس عنوان و توضیحات در یک خط بگو.
۲. یک سناریوی اورجینال برای انیمیشن کوتاه (۳۰ تا ۶۰ ثانیه) با همین موضوع بنویس.
۳. صحنه‌ها، دیالوگ‌ها و پرامپت تصویری هر صحنه را بنویس.
"""
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(prompt)
    return prompt


def main():
    api_key = os.getenv("YOUTUBE_API_KEY")
    if not api_key:
        sys.exit("متغیر محیطی YOUTUBE_API_KEY تنظیم نشده است. README را ببین.")

    try:
        videos = get_trending_videos(api_key)
    except HttpError as e:
        sys.exit(f"خطای API یوتیوب (کد {e.resp.status}): {e.reason}")

    if not videos:
        sys.exit("هیچ ویدیویی پیدا نشد.")

    top = videos[0]
    print("ویدیوی انتخابی:", top["title"], top["url"])
    save_script_prompt(top)
    print("پرامپت ساخته شد:", OUTPUT_FILE)


if __name__ == "__main__":
    main()

