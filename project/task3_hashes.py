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

r.delete("product:laptop")
r.hset("product:laptop", mapping={"name": "Laptop", "price": 35000, "quantity": 5})
print("Створено:", r.hgetall("product:laptop"))

r.hset("product:laptop", "price", 37000)

print("HGETALL:", r.hgetall("product:laptop"))

print("HGET price:", r.hget("product:laptop", "price"))