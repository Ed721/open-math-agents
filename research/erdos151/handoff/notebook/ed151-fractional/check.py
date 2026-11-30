from fractions import Fraction
import runpy

density = runpy.run_path('/tmp/ed151-dual-comparators/density.py')
charge = density['charge']
expected = [int(14*n*Fraction(17, 197)**2) for n in range(67,72)]
assert expected == [6,7,7,7,7]
for n in range(67,72):
    for t in range(1,(4 if n == 67 else 6 if n == 68 else expected[n-67])+1):
        g9, _, s9, _ = charge(n-t)
        assert (n-t)*g9+8*t*s9>0
for t, credit in [(5,90-10-Fraction(40,3)), (6,88)]:
    g9, _, s9, _ = charge(67-t)
    assert (67-t)*g9+credit*s9>0
g9, _, s9, _ = charge(68-7)
assert 61*g9+98*s9>0
print('Fractional 197/60 H14 case verified at orders 67–71.')
assert 72-int(14*72*Fraction(17,197)**2)>=65
for m in range(65,77):
    assert charge(m)[0]>0
print('Orders ≥72 verified by positive charge or R(3,14)≤77.')
