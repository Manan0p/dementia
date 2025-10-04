from rq import Queue
from redis import Redis
from config import settings

redis_conn = Redis.from_url(settings.REDIS_URL)
queue = Queue('dementia_queue', connection=redis_conn)

# Define long-running jobs here (ASR, feature extraction)
# In demo mode, tasks are not used but this provides a placeholder.
