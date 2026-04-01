"""
ADA40 Ternary Arithmetic Engine
================================
Creator: Adam Lee Hatchett | Hampton Roads VA | March 2026

Balanced ternary arithmetic: digits are {-1, 0, +1}
This is not binary with an extra value.
This is the natural arithmetic of a pressure field.
"""

import numpy as np


def to_ternary(n: int, n_trits: int = 16) -> np.ndarray:
    """Convert integer to balanced ternary array.
    Digits: {-1, 0, +1} (LSB first)
    """
    trits = []
    x = int(n)
    for _ in range(n_trits):
        r = x % 3
        if r == 2: r = -1
        trits.append(np.int8(r))
        x = (x - r) // 3
    return np.array(trits, dtype=np.int8)


def from_ternary(trits: np.ndarray) -> int:
    """Convert balanced ternary array back to integer."""
    return sum(int(t) * (3**i) for i, t in enumerate(trits))


def ternary_add(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Add two balanced ternary numbers with carry."""
    n = max(len(a), len(b)) + 1
    a = np.pad(a.astype(np.int16), (0, n-len(a)))
    b = np.pad(b.astype(np.int16), (0, n-len(b)))
    result = np.zeros(n, dtype=np.int8)
    carry  = 0
    for i in range(n):
        s = int(a[i]) + int(b[i]) + carry
        if   s >  1: result[i] = np.int8(s-3); carry =  1
        elif s < -1: result[i] = np.int8(s+3); carry = -1
        else:        result[i] = np.int8(s);   carry =  0
    return result


def ternary_neg(a: np.ndarray) -> np.ndarray:
    """Negate a balanced ternary number — just flip signs."""
    return (-a).astype(np.int8)


def ternary_sub(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Subtract: a - b = a + (-b)"""
    return ternary_add(a, ternary_neg(b))


def trit_multiply(a: np.ndarray, t: np.int8) -> np.ndarray:
    """Multiply ternary number by single trit {-1, 0, +1}.

    Three cases — no actual multiplication hardware needed:
      t = +1: pass through unchanged  (field expanding)
      t =  0: return zeros            (field equilibrium)
      t = -1: negate                  (field contracting)

    This is the core of why ternary is efficient.
    """
    if   t ==  1: return a.copy()
    elif t ==  0: return np.zeros_like(a)
    else:         return ternary_neg(a)


def info_density_comparison():
    """Print information density comparison: ternary vs binary."""
    print("Ternary vs Binary — Information Density")
    print(f"  Bit  (binary): log₂(2) = {np.log2(2):.4f} bits")
    print(f"  Trit (ternary): log₂(3) = {np.log2(3):.4f} bits")
    print(f"  Trit carries {(np.log2(3)-1)*100:.1f}% more information than bit")
    print()
    for digits in [8, 16, 20, 32]:
        bin_range = 2**digits
        tri_range = 3**digits
        print(f"  {digits} digits: binary={bin_range:>12,}  ternary={tri_range:>20,}")


if __name__ == '__main__':
    info_density_comparison()
    print()
    # Demo
    for n in [7, -5, 42, 100, -100]:
        t = to_ternary(n, 8)
        v = from_ternary(t)
        s = ' '.join(f'{int(x):+d}' for x in t)
        print(f"  {n:>6} → [{s}] → {v}")
