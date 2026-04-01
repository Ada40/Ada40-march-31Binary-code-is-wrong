"""
ADA40 XOR Example
==================
Simple demonstration of ADA40Net on XOR problem.
Shows memory and operation statistics.
Run: python3 examples/xor_example.py
"""

import numpy as np
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from core.ada40 import ADA40Net

np.random.seed(42)

X = np.array([[0,0],[0,1],[1,0],[1,1]], dtype=np.float32)
Y = np.array([[0],[1],[1],[0]],         dtype=np.float32)

print("="*62)
print("  ADA40 XOR EXAMPLE")
print("  Architecture: [2, 32, 16, 1]")
print("="*62)

net = ADA40Net([2, 32, 16, 1])

print("\n  Training (3000 epochs):\n")
losses = net.train(X, Y, epochs=3000, lr=0.05, verbose=True)

pred = net.forward(X)
acc  = np.mean((pred > 0.5) == Y) * 100
stats = net.stats()

print(f"\n  Final accuracy:    {acc:.1f}%")
print(f"  Final loss:        {losses[-1]:.5f}")
print(f"\n  Network stats:")
print(f"    Parameters:      {stats['params']:,}")
print(f"    Op reduction:    {stats['op_reduction']:.1%}")
print(f"    Mem reduction:   {stats['mem_reduction']:.1%}")
print(f"    Avg sparsity:    {stats['avg_sparsity']:.1%}")
print(f"    Memory (ADA40):  {stats['mem_trit_kb']:.4f} KB")
print(f"    Memory (Float32): {stats['mem_fp32_kb']:.2f} KB")
print()
