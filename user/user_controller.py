# import from packages
from fastapi import HTTPException
# import from files
from user.user_service import UserService

class UserController:
    def __init__(self, DB):
        self.uesr_service = UserService(DB)

    # Active users
    def active_user_controller(self, day):
        try:
            return self.uesr_service.get_active_user(day)
        except HTTPException as e:
            raise e  
        except Exception as e:
            print(e)
            raise HTTPException(status_code=500, detail='internal server error')
    # get offline cookie