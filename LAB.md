# Why timing matters

At 4 kHz one sample is 250 µs, or 4.5° of a 50 Hz cycle. With a
60° current lag and a pure 12 V RMS sine, the 1 A RMS fundamental
delivers 12 cos(60°) = 6 W. A delayed current channel instead gives
12 cos(64.5°) ≈ 5.17 W. Compare skew.csv with your own sweep.

The third harmonic adds 0.5 A RMS in quadrature to the RMS calculation.
Its product with the fundamental voltage averages to zero over whole
cycles. Thus apparent power is 12 sqrt(1 + 0.5²) ≈ 13.42 VA and
true power factor is about 0.447. Run python3 spectrum.py to isolate
the current components by projecting onto complex sinusoids.

## Implementation limits

For N pairs the AC power numerator is N sum(vi) − sum(v) sum(i).
Divide by N² and 10⁶ to convert millivolts times milliamps to watts.
Use the same expression with each channel squared for RMS. Each term
is at most 65535² × 32768², below 2⁶². Two such terms fit signed
64-bit subtraction. Only final reporting needs floating point.

Initialize Meter to zero per window. Rejected pushes leave state unchanged.
DC is intentionally removed, so genuine DC power is excluded. PF is NaN
when apparent power is zero. Signed power depends on current polarity.

## Timing experiment

Run python3 windows.py. Across 80 start offsets the worst error was
5.097 W for 60 samples and below 0.001 W for 80 samples. This assumes
exactly 50 Hz. A drifting input requires different window selection.

align.py discards unmatched ends to remove a known integer delay. Capture
extra samples so the remaining interval spans complete cycles. The viewer
uses a separately generated zero-delay baseline. It cannot infer sensor
delay from a load with unknown physical phase.
