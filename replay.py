from subprocess import check_output
from pathlib import Path


def measure(samples):
    data = ''.join(f'{v},{i}\n' for v,i in samples)
    exe = Path(__file__).resolve().with_name('meter')
    header,row = check_output([str(exe)],input=data,text=True).splitlines()
    return dict(zip(header.split(','),map(float,row.split(','))))
