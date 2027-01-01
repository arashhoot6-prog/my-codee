# my-codeeimport os
import json
from googleapiclient.discovery import build

# کلید API یوتیوب رو باید از Google Cloud Console بگیری
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY", "کلید_API_خودت_رو_بذار")

def get_trending_videos(region_code="US", max_results=5):
    youtube = build("youtube", "v3", developerKey=YOUTUBE_API_KEY)
    request = youtube.videos().list(
        part="snippet,statistics",
        chart="mostPopular",
        regionCode=region_code,
        maxResults=max_results
    )
    response = request.execute()
    videos = []
    for item in response.get("items", []):
        videos.append({
            "title": item["snippet"]["title"],
            "video_id": item["id"],
            "url": f"https://www.youtube.com/watch?v={item['id']}",
            "views": item["statistics"].get("viewCount"),
            "description": item["snippet"]["description"]
        })
    return videos

def save_script_prompt(video):
    prompt = f"""
تو یک کارگردان انیمیشن هستی.
این ویدیوی پربازدید یوتیوب را در نظر بگیر:
عنوان: {video['title']}
لینک: {video['url']}
توضیحات: {video['description']}

۱. سناریوی این ویدیو را خلاصه کن.
۲. آن را به یک سناریوی انیمیشن کوتاه (۳۰ تا ۶۰ ثانیه) تبدیل کن.
۳. صحنه‌ها، دیالوگ‌ها و پرامپت تصویری هر صحنه را بنویس.
"""
    with open("prompt_for_claude.txt", "w", encoding="utf-8") as f:
        f.write(prompt)
    return prompt

if __name__ == "__main__":
    videos = get_trending_videos()
    if videos:
        top = videos[0]
        print("ویدیوی انتخابی:", top["title"], top["url"])
        save_script_prompt(top)
        print("پرامپت ساخته شد: prompt_for_claude.txt")
