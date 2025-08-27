from fastapi import FastAPI

from sr.router import home


app = FastAPI()

app.include_router(home.router)