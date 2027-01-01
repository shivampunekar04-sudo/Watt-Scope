"""Synchronous current detection for complete cycles at 80 samples per cycle."""
from cmath import exp, phase
from math import tau, sqrt, degrees
from waves import wave


def phasor(pairs,h):
    if not pairs or len(pairs)%80 or not isinstance(h,int) or not 1<=h<40:
        raise ValueError('Use whole cycles and harmonics 1 through 39')
    total = sum(i*exp(-1j*tau*h*k/80) for k,(_,i) in enumerate(pairs))
    return 1j*sqrt(2)*total/(1000*len(pairs))


if __name__ == '__main__':
    samples = list(wave())
    for h in (1,3):
        z = phasor(samples,h)
        print(h,abs(z),'A RMS',degrees(phase(z)),'degrees from sine')
