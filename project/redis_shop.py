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

r.delete("shop:products")

r.lpush("shop:products", "Laptop")       # [Laptop]
r.rpush("shop:products", "Phone")        # [Laptop, Phone]
r.rpush("shop:products", "Headphones")   # [Laptop, Phone, Headphones]

print("shop:products =", r.lrange("shop:products", 0, -1))

r.expire("shop:products", 300)
print("TTL shop:products =", r.ttl("shop:products"), "сек")