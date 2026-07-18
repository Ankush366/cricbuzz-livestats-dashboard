import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_HOST = os.getenv("API_HOST")

DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = "Rohan@123"
DB_NAME = "cricbuzz_db"