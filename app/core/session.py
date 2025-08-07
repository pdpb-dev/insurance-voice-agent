import json
import redis
from typing import Dict, Optional
from app.config import settings

class SessionStore:
    def __init__(self):
        self.redis = redis.Redis(
            host=settings.REDIS_HOST,
            port=settings.REDIS_PORT,
            db=0,
            decode_responses=True
        )
        self.ttl_seconds = 3600  # 1 hour session expiry

    def get(self, call_sid: str) -> Dict:
        data = self.redis.get(call_sid)
        if data:
            return json.loads(data)
        session = {"state": "opening", "answers": []}
        self.redis.setex(call_sid, self.ttl_seconds, json.dumps(session))
        return session

    def update(self, call_sid: str, user_input: str,state: str):
        session = self.get(call_sid)
        session["answers"].append(user_input)
        session["state"] = state
        self.redis.setex(call_sid, self.ttl_seconds, json.dumps(session))

    def reset(self, call_sid: str):
        self.redis.delete(call_sid)

session_store = SessionStore()
