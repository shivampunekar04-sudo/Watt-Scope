#ifndef METER_H
#define METER_H
#include <stdint.h>
#include <stdbool.h>
// Zero-initialize once per measurement window. Inputs are mV and mA.
typedef struct { int64_t n,v,i,vv,ii,vi; } Meter;
typedef struct { double volts, amps, watts, va, pf; } Result;
bool push(Meter *m, int16_t v, int16_t i);
bool read_ac(const Meter *m, Result *r);
#endif
