"""12 V RMS, 1 A fundamental, 50 Hz sampled at 4 kHz."""
from math import sin, tau, radians, sqrt


def wave(lag=60, third=0.5, count=160, delay=0):
    for k in range(count):
        x = tau*k/80
        y = tau*(k-delay)/80-radians(lag)
        yield (round(12000*sqrt(2)*sin(x)),
               round(1000*sqrt(2)*(sin(y)+third*sin(3*y))))


if __name__ == '__main__':
    for pair in wave():
        print(*pair,sep=',')
