# test_redis.py
import redis
from backend.config import settings

client = redis.Redis(
    host=settings.REDIS_HOST,
    port=settings.REDIS_PORT,
    db=settings.REDIS_DB,
    password=settings.REDIS_PASSWORD,
    decode_responses=True      # returns str instead of bytes
)

try:
    response = client.ping()
    print(f"Redis connected: {response}")   # Redis connected: True

    client.set("test_key", "hello_redis", ex=10)  # expires in 10s
    value = client.get("test_key")
    print(f"Test value: {value}")           # Test value: hello_redis

except redis.ConnectionError as e:
    print(f"Connection failed: {e}")