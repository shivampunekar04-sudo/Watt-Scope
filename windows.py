"""Compare worst real power error over all starting phases on the sample grid."""
from waves import wave
from replay import measure


def worst(n):
    data = list(wave(count=n+80))
    return max(abs(measure(data[k:k+n])['watts']-6) for k in range(80))


if __name__ == '__main__':
    for n in (60,80,100,160):
        print(n,worst(n))
