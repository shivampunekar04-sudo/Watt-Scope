"""Undo a known integer delay by dropping unmatched endpoints."""
def align(rows,delay):
    if not isinstance(delay,int) or len(rows)-abs(delay)<2:
        raise ValueError('Need two overlapping pairs')
    return [(rows[k][0],rows[k+delay][1])
            for k in range(max(0,-delay),len(rows)-max(0,delay))]
