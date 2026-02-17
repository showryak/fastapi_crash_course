import time
from fastapi import Request

async def  timming_middleware(request: Request, call_next):
    start = time.perf_counter()
    response = await call_next(request)
    end = time.perf_counter()
    process_time = end - start
    response.headers["X-Process-Time"] = str(process_time)
    return response