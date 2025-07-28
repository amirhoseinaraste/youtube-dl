# import from packages
from fastapi import APIRouter

# from files

from user.user_service import UserService
from user.user_controller import UserController
from utils.logger import setup_logger

logger = setup_logger('user router')


class UserRouter:
    def __init__(self, DB):

        self.router = APIRouter(prefix='/user',tags=["Users"])

        self.user_service = UserService(DB)
        self.user_controller = UserController(DB)
        
        @self.router.get('/count')
        async def get_user_count():
            return self.user_service.get_all_user()
        
        @self.router.get('/active/{day}')
        async def get_active_user_by_day(day):
            return self.user_controller.active_user_controller(day)