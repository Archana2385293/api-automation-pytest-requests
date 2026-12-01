import os

# Free public fake REST API used for practice: https://jsonplaceholder.typicode.com
BASE_URL = os.getenv("BASE_URL", "https://jsonplaceholder.typicode.com")
TIMEOUT = int(os.getenv("TIMEOUT", "15"))

# A request slower than this (seconds) fails the performance check
MAX_RESPONSE_TIME = float(os.getenv("MAX_RESPONSE_TIME", "3"))
