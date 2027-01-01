from waves import wave
from replay import measure


def sweep():
    yield 'delay_samples,delay_us,watts,pf'
    for delay in range(-5,6):
        r = measure(wave(delay=delay))
        yield f"{delay},{delay*250},{r['watts']:.6f},{r['pf']:.6f}"


if __name__ == '__main__':
    print(*sweep(),sep='\n')
