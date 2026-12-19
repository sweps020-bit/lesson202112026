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

r.set("shop:name", "My Online Shop")
r.set("shop:status", "active", ex=60)

print("shop:name =", r.get("shop:name"))
print("shop:status =", r.get("shop:status"))