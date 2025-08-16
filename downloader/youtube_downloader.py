# import from packages
import subprocess
import concurrent.futures
import time
import json
import requests
from bson import ObjectId
import os
import yt_dlp

# import from files
from link.link_service import LinkService
from DB.database import DB
from utils.logger import setup_logger
logger = setup_logger('downloader')
class Downloader:
    def __init__(self, DB:DB):
        self.link_services = LinkService(DB)
    def content_downloader(self, id):
        # پیدا کردن محتوا
        content = self.link_services.get_content("_id", ObjectId(id))

        # بررسی و به‌روزرسانی کوکی‌ها قبل از دانلود
        #self.check_cookies_validity()
        
        content_id = content['_id']
        
        # اطمینان از وجود پوشه downloads
        downloads_dir = f'./downloads/{content_id}'
        if not os.path.exists(downloads_dir):
            os.makedirs(downloads_dir)
        
        # در Docker، ffmpeg در PATH سیستم قرار دارد
        # نیازی به تنظیم ffmpeg_location نیست
        
        # ابتدا ydl_opts را تعریف کن تا همیشه مقداردهی اولیه شود
        link_type = content['type']

        # مقداردهی اولیه تنظیمات دانلود
        ydl_opts = {
            'format': 'best',  # ساده‌ترین حالت - بهترین کیفیت موجود
            'noplaylist': True,
            # ffmpeg_location حذف شد چون در Docker در PATH است
            'outtmpl': os.path.join(downloads_dir, '%(title)s.%(ext)s'),
            'writeinfojson': True,
            'cookiefile': 'cookies.txt',
            'quiet': True,
            'no_warnings': True,
            # تنظیمات اضافی برای جلوگیری از تشخیص bot
            'extractor_retries': 3,
            'fragment_retries': 3,
            'retries': 3,
            'file_access_retries': 3,
            'http_chunk_size': 10485760,  # 10MB chunks
            'sleep_interval': 1,
            'max_sleep_interval': 5,
            'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'referer': 'https://www.youtube.com/',
            'headers': {
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
                'Accept-Language': 'en-us,en;q=0.5',
                'Accept-Encoding': 'gzip,deflate',
                'Accept-Charset': 'ISO-8859-1,utf-8;q=0.7,*;q=0.7',
                'DNT': '1',
            },
            'ignoreerrors': True,  # اگر ویدیو در دسترس نبود، خطا نده و ادامه بده
            'skip_download': False,
        }

        # اگر موزیک بود، تنظیمات را برای دانلود mp3 تغییر بده
        if link_type == "music":

            ydl_opts['cookiefile'] = 'music_cookies.txt'

            ydl_opts.update({
                'format': 'bestaudio/best',
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',

                }],
                'noplaylist': False,  # موزیک پلی‌لیست هم ساپورت شود
            })
            logger.info("🎵 تنظیمات دانلود موزیک فعال شد.")


        try:
            logger.info(f"🔄 شروع دانلود برای لینک: {content['link']}")
            logger.info(f"📁 مسیر دانلود: {downloads_dir}")
            logger.info(f"⚙️ تنظیمات yt-dlp: {ydl_opts}")
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(content['link'], download=True)
                logger.info(f"✅ دانلود کامل شد: {info.get('title', 'Unknown')}")
                
        except Exception as e:
            logger.info(f'❌ خطا در دانلود: {str(e)}')
            logger.info(f'🔍 جزئیات خطا: {type(e).__name__}')
            return None

        # پیدا کردن مسیر فایل دانلود شده
        if 'requested_downloads' in info and info['requested_downloads']:
            file_path = info['requested_downloads'][0]['filepath']
        elif 'filepath' in info:
            file_path = info['filepath']
        else:
            logger.info("⚠️ مسیر فایل پیدا نشد!")
            return None

        folder_path = os.path.dirname(file_path)
        files = os.listdir(folder_path)
        media_files = [f for f in files if f.endswith(('.mp4', '.mp3'))]
        
        # به‌روزرسانی مسیر فایل‌ها در دیتابیس
        if media_files:
            full_paths = [os.path.join(folder_path, f) for f in media_files]
            self.link_services.update_content({'path': full_paths, 'state': 'downloaded'}, ObjectId(id))
            logger.info(f"✅ دانلود کامل شد: {len(media_files)} فایل")
        
        return True

    # get caption method
    def get_caption(self, id):
        content = self.link_services.get_content("_id",ObjectId(id))
        
        if not content or 'path' not in content or not content['path']:
            return "محتوا دانلود شد"
        
        # استفاده از مسیر فایل دانلود شده
        file_path = content['path'][0]
        file_name = os.path.basename(file_path)
        title = os.path.splitext(file_name)[0]  # حذف پسوند فایل
        
        # take sponsers
        sponser = '@RapkiingNews'
        bot_id = '@Rapkinginstagram_bot'

        # make caption 
        caption = f"📥 {title}\n\nSponser {sponser}\n\nDownloading by {bot_id}"
        
        return caption
    def get_cookie(self):
                
        # send request to api and take cookies
        response = requests.get('https://ef3zmpqkbb47.contigolibre.com/api/cookies/online', verify=False)

        # check response status
        if response.status_code == 200:

            data = response.json()
            cookie = data["data"]["online_cookie"]["value"]
            if cookie:
                with open("cookies.txt", "w") as file:
                    file.write(cookie) 
            
                logger.info("✅ Cookies saved successfully!")
            else:
                logger.info("⚠️ No valid cookies found.")
        else:
            logger.info(f"❌ Failed to fetch cookies. Status code: {response.status_code}")

    def check_cookies_validity(self):
        """بررسی اعتبار کوکی‌ها و به‌روزرسانی در صورت نیاز"""
        try:
            if not os.path.exists('cookies.txt'):
                logger.info("⚠️ Cookies file not found. Fetching new cookies...")
                self.get_cookie()
                return
            
            # بررسی سن فایل کوکی (اگر بیشتر از 1 ساعت باشد، به‌روزرسانی کن)
            file_age = time.time() - os.path.getmtime('cookies.txt')
            if file_age > 3600:  # 1 hour
                logger.info("⚠️ Cookies are old. Updating...")
                self.get_cookie()
            else:
                logger.info("✅ Cookies are still valid")
                
        except Exception as e:
            logger.error(f"Error checking cookies validity: {e}")
            self.get_cookie()

    def updating_cookies(self, inteval = 150):
        while True:
            try:
                self.check_cookies_validity()
                time.sleep(inteval)
            except Exception as e:
                logger.error(f"Error in cookie update loop: {e}")
                time.sleep(60)  # Wait 1 minute before retry
