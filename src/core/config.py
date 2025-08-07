import os
from functools import lru_cache

class Config:
    pass

@lru_cache(maxsize=None)
def _config():
    return Config()

config = _config()
