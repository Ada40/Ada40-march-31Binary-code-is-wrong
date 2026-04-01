"""
ADA40 Field Demo
=================
Shows the pressure field breathing cycle and ternary arithmetic.
Run: python3 examples/field_demo.py
"""

import numpy as np
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from core.ada40 import tri, psi21, breathing, T_PHI
from core.ternary import to_ternary, from_ternary, ternary_add

PHI = 1.618033988749895

print("="*62)
print("  ADA40 PRESSURE FIELD DEMONSTRATION")
print("  Creator: Adam Lee Hatchett | Hampton Roads VA | March 2026")
print("="*62)

# ── Field breathing cycle ──────────────────────────────────────
print(f"\n  One full breathing cycle (T_φ = {T_PHI:.2f})")
print(f"  {'t':>8}  {'tri(t)':>8}  {'P(t)':>8}  {'State'}")
print(f"  {'─'*50}")

states = {1:'EXPANDING', 0:'EQUILIBRIUM', -1:'CONTRACTING'}
for frac in [0, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]:
    t  = frac * T_PHI
    tr = tri(t)
    P  = breathing(t)
    print(f"  {t:>8.2f}  {int(tr):>8}  {P:>8.4f}  {states[int(tr)]}")

# ── Ψ₂₁ vorticity ─────────────────────────────────────────────
print(f"\n  Ψ₂₁(r) — Fibonacci vorticity across the field")
print(f"  {'r':>6}  {'Ψ₂₁(r)':>10}")
print(f"  {'─'*20}")
for r in np.linspace(0, 1, 11):
    print(f"  {r:>6.2f}  {psi21(r):>10.5f}")

# ── Ternary arithmetic ─────────────────────────────────────────
print(f"\n  Ternary arithmetic — balanced base 3")
print(f"  {'Decimal':>10}  {'Trits (LSB first)':>28}  {'Verify':>8}")
print(f"  {'─'*50}")
for n in [7, -5, 13, 42, -42, 100]:
    trits = to_ternary(n, 8)
    verify = from_ternary(trits)
    s = ' '.join(f'{int(t):+d}' for t in trits[:6]) + '..'
    print(f"  {n:>10}  {s:>28}  {verify:>8}")

print(f"\n  Addition: 13 + 7 = ?")
a = to_ternary(13, 8)
b = to_ternary(7, 8)
c = ternary_add(a, b)
print(f"    13 = [{' '.join(f'{int(t):+d}' for t in a[:5])}...]")
print(f"     7 = [{' '.join(f'{int(t):+d}' for t in b[:5])}...]")
print(f"    20 = [{' '.join(f'{int(t):+d}' for t in c[:5])}...]  → {from_ternary(c)}")

print(f"\n  Information density:")
print(f"    Binary trit: log₂(2) = {np.log2(2):.4f} bits")
print(f"    Ternary trit: log₂(3) = {np.log2(3):.4f} bits")
print(f"    Advantage: +{(np.log2(3)-1)*100:.1f}% per digit")
print()
