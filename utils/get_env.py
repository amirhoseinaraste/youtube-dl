# import package 
import os
from dotenv import load_dotenv

# get key value form .env
def get_env(key: str):
    # config env
    load_dotenv()

    return os.getenv(key)