# import from packages
from fastapi import APIRouter
from .user_router import UserRouter
from utils.logger import setup_logger

logger = setup_logger('Router')
class Router:
    def __init__(self, DB):
        self.router = APIRouter()
        
        self.uesr_router = UserRouter(DB)
        self.router.include_router(router= self.uesr_router.router)