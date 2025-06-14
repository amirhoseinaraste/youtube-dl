# # import from packages
# from fastapi import APIRouter
# from fastapi import Request
# from aiogram.types import Update

# # import from files
# from utils.logger import setup_logger
# logger = setup_logger('webhook router')
# class WebhookRouter:
#     def __init__(self):
#         self.router = APIRouter()

#         @self.router.post('/webhook')
#         async def webhook_router(request: Request): 
#             req = await request.json()
#             update = Update(**req)
#             logger.info(f'Processed:{update.update_id}')
#             await self.bot.
