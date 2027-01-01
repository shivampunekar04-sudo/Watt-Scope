"""Two-pass floating-point reference using explicit centered samples."""
from statistics import fmean, pstdev


def reference(samples):
    v,i = zip(*samples)
    a,b = fmean(v),fmean(i)
    p = fmean((x-a)*(y-b) for x,y in zip(v,i))/1e6
    vr,ir = pstdev(v)/1000,pstdev(i)/1000
    s = vr*ir
    return dict(volts=vr,amps=ir,watts=p,va=s,pf=p/s if s else float('nan'))
