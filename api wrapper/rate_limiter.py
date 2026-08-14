import time
from collections import deque
import config

requests = deque()

def check_rate_limit():
    now = time.time()

    while requests and now - requests[0] > 1:
        requests.popleft()

    if len(requests) >= config.RATE_LIMIT:
        return False

    requests.append(now)
    return True