from sqlalchemy import create_engine
import os


db_user = os.getenv("DB_USER")
db_pw = os.getenv("DB_PW")
db_host = os.getenv("DB_HOST")
db_port = os.getenv("DB_PORT")
db_name = os.getenv("DB_NAME")

engine = create_engine(f"postgresql://{db_user}:{db_pw}@{db_host}:{db_port}/{db_name}", echo=True)
