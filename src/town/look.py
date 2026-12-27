"""look.py x z angle dist lift pitch -> an eye-view spec looking at a thing from `angle` (0 = from the south, looking north)"""
import sys, math
def at(x, z, a, d, lift=.0, pitch=.15): return f"{x + math.sin(a) * d:.2f} {z + math.cos(a) * d:.2f} {a:.2f} {pitch} 0 {lift}"
if __name__ == '__main__':
    for q in sys.argv[1:]: n, *v = q.split(); print(f"{n} {at(*map(float, v))}")
