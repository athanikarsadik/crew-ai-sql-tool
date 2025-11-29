import os
from pyprojroot import here
from dotenv import load_dotenv

load_dotenv()  

DB_SERVER = os.environ.get("DATABASE_SERVER")
DB_NAME = os.environ.get("DATABASE_NAME")
DB_USER = os.environ.get("DATABASE_USER")
DB_PASSWORD = os.environ.get("DATABASE_PASSWORD")

OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY") 

CONNECTION_STRING = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_SERVER}/{DB_NAME}"