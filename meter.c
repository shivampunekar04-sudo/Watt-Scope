#include "meter.h"
#include <math.h>

bool push(Meter *m, int16_t v, int16_t i){
    if (!m || m->n >= 65535) return false;
    m->n++;
    m->v += v;
    m->i += i;
    m->vv += (int64_t)v*v;
    m->ii += (int64_t)i*i;
    m->vi += (int64_t)v*i;
    return true;
}

bool read_ac(const Meter *m, Result *r){
    if (!m || !r || m->n < 2) return false;
    // Remove DC before converting to floating point.
    int64_t n = m->n;
    double scale = 1000.0*n;
    r->volts = sqrt(n*m->vv - m->v*m->v)/scale;
    r->amps = sqrt(n*m->ii - m->i*m->i)/scale;
    r->watts = (n*m->vi - m->v*m->i)/(scale*scale);
    r->va = r->volts*r->amps;
    r->pf = r->va ? r->watts/r->va : NAN;
    return true;
}
