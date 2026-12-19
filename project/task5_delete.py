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

print("Видалено shop:status:", r.delete("shop:status"))
print("Видалено shop:products:", r.delete("shop:products"))

print("shop:status існує:", bool(r.exists("shop:status")))
print("shop:products існує:", bool(r.exists("shop:products")))