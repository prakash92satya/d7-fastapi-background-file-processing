from app.core.config import redis_client
import json

CACHE_KEY = "tasks"

def get_tasks_cache():
    data = redis_client.get(CACHE_KEY)
    if data:
        return json.loads(data)
    return None

def set_tasks_cache(tasks):
    redis_client.set(CACHE_KEY, json.dumps(tasks), ex=60)