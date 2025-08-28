from fastapi import FastAPI

from sr.router import home
from sr.exceptinon import register_exception_handlers


app = FastAPI()

app.include_router(home.router)
register_exception_handlers(app)