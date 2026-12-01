import os

from dotenv import load_dotenv


load_dotenv()

USERS_URL = os.getenv("USERS_URL", " ")
LESSONS_URL = os.getenv("LESSONS_URL", " ")
