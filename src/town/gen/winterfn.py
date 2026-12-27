import math, functools
@functools.lru_cache(200000)
def _h(n, k): x = math.sin(n * 127.1 + k * 311.7) * 43758.5453; return x - math.floor(x)
def vnoise(x, k=0): i = math.floor(x); f = x - i; f = f * f * (3 - 2 * f); return _h(i, k) * (1 - f) + _h(i + 1, k) * f
