"""Cross-check all withheld decisions by direct support census."""
from audit import supports, clause
for line in open("transfer.txt"):
    fields = line.split()
    if fields[3:4] != ["transfer"]:
        continue
    n,a,b = map(int,fields[:3])
    live = (1 << (1 << (n//2))) - 1
    for red,k in [(True,a),(False,b)]:
        for support in sorted(supports(n,k),key=int.bit_count):
            live &= ~clause(n,support,red)
            if not live:
                break
    assert fields[4] == ("yes" if live else "empty")
    print(n,a,b,live.bit_count(),flush=True)
