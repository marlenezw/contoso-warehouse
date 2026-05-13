"""Rate-limit middleware. Emits Retry-After + X-RateLimit-Reset on 429."""
from time import time

def attach_rate_limit_headers(response, *, reset_at: int) -> None:
    retry_after = max(0, reset_at - int(time()))
    response.headers["Retry-After"] = str(retry_after)
    response.headers["X-RateLimit-Reset"] = str(reset_at)
