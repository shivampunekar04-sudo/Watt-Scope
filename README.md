# Watt-Scope

Simulate an AC meter with two integer sample streams. Change load phase,
third harmonic strength and sampling skew to see why watts and VA differ.

## Run on Linux

Use a C11 compiler, GNU Make and Python 3.10+ in the repository root.

```sh
make test
./meter < load.csv
python3 skew.py
make sanitize
```

The example should read approximately 12.000 V, 1.118 A, 6.001 W,
13.417 VA and PF 0.4473. The CLI expects 2–65535 LF-terminated
headerless rows of signed 16-bit mV,mA samples. Invalid input returns 2.
Generate the supplied trace with python3 waves.py.

## Interactive scope

```sh
python3 -m pip install PyQt5
python3 scope.py
python3 check_gui.py
```

The scope starts with a deliberate one-sample delay. Set it to zero
to match load.csv. Use python3 scope.py --capture for a PNG.

See [lab notes](LAB.md) for equations, integer bounds and timing experiments.
All data is simulated. No physical sensing circuit or MCU was tested.
