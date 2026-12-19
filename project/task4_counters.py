import os

import redis
from dotenv import load_dotenv

load_dotenv()

r = redis.Redis(
    host=os.getenv("REDIS_HOST"),
    port=int(os.getenv("REDIS_PORT")),
    username=os.getenv("REDIS_USERNAME", "default"),
    password=os.getenv("REDIS_PASSWORD"),
    decode_responses=True,
)

r.delete("shop:visitors")
r.set("shop:visitors", 0)

for _ in range(5):
    r.incr("shop:visitors")

r.incrby("shop:visitors", 100)

print("Поточне значення shop:visitors:", r.get("shop:visitors"))