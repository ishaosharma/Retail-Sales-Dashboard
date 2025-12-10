# src/utils.py
import time, functools
from typing import Iterable, Iterator, List
 
def timer(func):
    """Simple timing decorator that prints execution time (useful during dev)."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        t0 = time.time()
        res = func(*args, **kwargs)
        t1 = time.time()
        print(f"[TIMER] {func.__name__} took {t1-t0:.3f}s")
        return res
    return wrapper
 
def chunked_iterable(iterable: Iterable, n: int) -> Iterator[List]:
    """Yield lists of length n from iterable (last chunk may be shorter)."""
    it = iter(iterable)
    while True:
        chunk = []
        try:
            for _ in range(n):
                chunk.append(next(it))
            yield chunk
        except StopIteration:
            if chunk:
                yield chunk
            break
 
