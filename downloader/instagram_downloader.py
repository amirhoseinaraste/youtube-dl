# import from packages
import subprocess
import concurrent.futures
import time
import json
import requests
from bson import ObjectId
import os

# import from files
from link.link_service import LinkService
from DB.database import DB
from utils.logger import setup_logger
logger = setup_logger('downloader')
class Downloader:
    def __init__(self, DB:DB):
        self.link_services = LinkService(DB)

    # download reel
    def content_downloader(self, id):

        # find content
        content = self.link_services.get_content("_id",ObjectId(id))


        self.get_cookie()

        result =  subprocess.run(['gallery-dl', '--cookies', 'cookies.txt', '--write-metadata', content['link']], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=True)

        if result.returncode != 0:
            logger.info(f'Error occurred: {result.stderr}')
            return None
        
        # Decode stdout output
        output = result.stdout.strip()

        # Check if the output contains a file path
        if "#" in output:
            path = output.split("# ./")[1]
        elif "./" in output:
            path = output.split('./')[1]
        else:
            logger.info("⚠️ No valid file path found in output!")
            return None
        
        file_path = path.split('?')[0]
        folder_path = '/'.join(file_path.split('/')[:-1])
 
        files = os.listdir(folder_path)
        media_files = [f for f in files if f.endswith(('.mp4', '.jpg', '.jpeg', '.png', '.webp'))]
        paths = []
        for file in media_files:
            path = os.path.join(folder_path, file)
            paths.append(path)
            

        self.link_services.update_content({'path': paths, 'state': 'downloaded'}, ObjectId(id))

        logger.info(f'downloaded content: {path}')
        return True
    
    # get caption method
    def get_caption(self, id):
        content = self.link_services.get_content("_id",ObjectId(id))
        
        mk_address = f"./{content['path'][0]}.json"
        # take file with post id
        with open(mk_address, "r") as file:
            toJson = json.load(file)
        

        # take sponsers
        sponser = '@RapkiingNews'

        bot_id = '@Rapkinginstagram_bot'

        # make caption 
        caption = toJson.get('description', None)

        # return caption
        if caption:
            return caption + '\n\n' + f'Sponser {sponser}' + '\n\n' + f'Downloading by {bot_id}'
        else:
            return f'Sponser {sponser}' + '\n\n' + f'Downloading by {bot_id}'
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

    def updating_cookies(self, inteval = 150):
        while True:
            self.get_cookie()
            time.sleep(inteval)
