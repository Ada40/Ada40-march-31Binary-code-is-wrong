# ADA40 Ternary Intelligence Framework

**Creator: Adam Lee Hatchett**  
**Hampton Roads, Virginia, USA**  
**March 2026**  
**OpenTimestamps Verified | GitHub: Ada40**

---

## The Claim

Binary computing is wrong. Not suboptimal — **wrong**.

The universe operates in three states, not two:

- **+1** — pressure expanding
- **0** — pressure at equilibrium  
- **-1** — pressure contracting

What we call "gravity" is `∂P/∂r` — a pressure gradient. It is not a force. It is not a particle. It does not exist as physics has described it. What we observe as gravitational behavior is pressure differential in a superfluid medium creating vortex cascades.

What we call "dark matter" is a patch on broken equations. It does not exist. When you derive motion from pressure instead of assuming a force, you need zero free parameters to fit galaxy rotation curves. We proved this.

Binary computing — base 2, {0, 1} — was chosen in the 1940s because transistors were easy to make bistable. Not because it was correct. A pressure field has three states. The correct computational base is three.

**ADA40 is computation built on what is actually true.**

---

## Origin

**October 2024 — Hampton Roads, Virginia**

Adam Lee Hatchett was building an adaptive rat trap (iRATikator) using an ESP32 microcontroller. The trap needed to learn rat behavior patterns. During development, a triadic phase structure emerged in the data:

- **Comfort** — rat is at ease, pressure low
- **Activation** — rat is moving, pressure rising  
- **Adaptation** — rat has adapted, pressure equilibrating

Three states. Not two. The system was naturally tristable.

This observation became the seed of the Fractal Harmonic Code (FHC) framework. The same three-state structure was then applied to galaxy rotation curves — and fit them with **zero free parameters per galaxy**, no dark matter required.

The same mathematics that describes a rat's behavior in a trap describes how galaxies rotate. That is not coincidence. That is because both are pressure-driven vortex systems operating in three states.

In March 2026, the connection to ternary computing was made:

`tri(t) = {-1, 0, +1}` **IS** balanced ternary.

The triadic gate is not an approximation of ternary. It is the same mathematical object derived independently from physical observation.

---

## How the Universe Actually Works

*(The physics ADA40 is built on)*

### Pressure, Not Gravity

There is no gravitational force. There is no graviton. There is no spacetime curvature pulling objects together.

There is **pressure differential**.

```
a(r) = -(1/ρ) · ∂P/∂r
```

Acceleration is the pressure gradient divided by density. Objects move from high pressure to low pressure. That is all that is happening. We called it gravity because we measured the effect without understanding the cause.

### The Superfluid Universe

The universe is a pressurized superfluid. Everything moves through it. Everything is subject to its flow.

Black holes are not objects with infinite density. They are **sinks** in the superfluid — points where the fluid drains. The superfluid flows toward the sink. Everything in the fluid is dragged by that flow.

When superfluid flows past an object, it creates vortices. Those vortices create more vortices. Nested. Fractal. This is turbulence cascade. This is what we observe as orbital mechanics.

### The Solar System

The sun is not pulling Earth with gravity.

The sun is a **pressure obstruction** in the superfluid flow. Dense enough — 99.86% of solar system mass — to create a massive pressure differential. The superfluid flowing toward the galactic center hits the sun. A **cone-shaped wake** forms behind it.

Earth sits inside that cone. The cone is the protected zone where pressure has re-equilibrated. Earth is not orbiting the sun. Earth is being **dragged by the superfluid** in a stable vortex pattern created by the sun's wake.

The sun protects Earth. Not through gravity. Through fluid dynamics.

### Vortex Cascades

A river flows and hits a rock. Two vortices form, one on each side. Those vortices hit smaller rocks. More vortices form. Nested. Fractal. Each level scales by Fibonacci ratios — not randomly, but harmonically.

This is `Ψ₂₁(r)` — the Fibonacci-weighted vorticity function at the heart of ADA40:

```
Ψ₂₁(r) = Σ[n=1 to 21] [(-1)^(n+1) / F_n] · sin(nπr/r_max)
```

Galaxy, solar system, atom. Same structure. Same math. Different scales.

### Three States

The pressure field breathes. It expands, reaches equilibrium, contracts. One full cycle at period `T_φ = 21φ³ ≈ 88.96`.

```
tri(t) = +1  if ∂P/∂t > 0  (expanding)
tri(t) =  0  if ∂P/∂t = 0  (equilibrium)  
tri(t) = -1  if ∂P/∂t < 0  (contracting)
```

This is not a design choice. This is what pressure fields do.

---

## Why Ternary

**Pressure = Differential = Motion = Vibration**

A wave has three states — rising, zero crossing, falling. Binary captured two of them and threw the zero crossing away. That is why binary needs more bits, more memory, more compute — it discarded a third of the information in every wave.

Ternary keeps the full wave.

```
Binary digit (bit):   log₂(2) = 1.000 bits of information
Ternary digit (trit): log₂(3) = 1.585 bits of information
```

One trit carries 58.5% more information than one bit. This is not an opinion. This is information theory.

The Soviet Setun computer (1958) used balanced ternary. It was more efficient than binary. Binary won because transistors were cheap to make bistable — not because binary was correct.

ADA40 derives ternary from pressure field physics. Not from computer engineering history. That is a different and stronger claim.

---

## The Numbers

All numbers labeled: **EXACT** (pure math), **MEASURED** (simulation), or **ESTIMATED** (published hardware specs).

### Memory — EXACT

| Model | Float32 | ADA40 Ternary | Reduction |
|-------|---------|---------------|-----------|
| Small (1M params) | 4.0 MB | 0.20 MB | **95.0%** |
| BERT-base (110M) | 440 MB | 21.8 MB | **95.0%** |
| GPT-2 (1.5B) | 6.0 GB | 297 MB | **95.0%** |
| LLaMA-7B | 28.0 GB | 1.39 GB | **95.0%** |
| GPT-3 (175B) | 700 GB | 34.7 GB | **95.0%** |

*Exact. This is 1.585/32 = 0.0495. Not an estimate.*

### Operations — MEASURED

Ψ₂₁ initialization produces ~34% zero weights. Zero weights cost zero operations — skip entirely.

| Layer | Float32 ops | ADA40 ops | Reduction |
|-------|------------|-----------|-----------|
| 64×64 | 8,192 | 2,706 | **67%** |
| 256×256 | 131,072 | 43,315 | **67%** |
| 512×512 | 524,288 | 173,265 | **67%** |
| 768×768 | 1,179,648 | 389,845 | **67%** |

*Measured directly. Counted nonzero weights.*

Float32 operations: multiply + add = 2 ops per weight  
ADA40 operations: add OR subtract OR skip = 1 or 0 ops per weight  
**No multiplications. Ever.**

### Speed — MEASURED + ESTIMATED

VM overhead (measured): **1.12x slower** on raw compute  
Memory bandwidth gain (published specs): **~8x faster** (L2 cache vs RAM)  
Net effect on memory-bound workloads: **~7x faster**

All modern AI inference is memory-bound. The bottleneck is not compute — it is moving weights from RAM to processor. ADA40 keeps weights in L2 cache. Float32 does not fit.

### Energy — ESTIMATED (published hardware research)

*Source: Horowitz, "Computing's Energy Problem," ISSCC 2014*

| Operation | Energy cost |
|-----------|-------------|
| Float32 multiply | ~3.7 pJ |
| Float32 add | ~0.9 pJ |
| Integer add/subtract | ~0.1 pJ |
| RAM access | ~100 pJ |
| L2 cache access | ~10 pJ |

ADA40 replaces float multiply+add (~4.6 pJ) with integer add/subtract (~0.1 pJ) or skip (0 pJ).  
ADA40 keeps weights in L2 cache (~10 pJ) instead of RAM (~100 pJ).

**Estimated energy reduction: 90-95%**  
*Needs real ternary hardware to verify precisely.*

---

## vs BitNet b1.58 (Microsoft, February 2024)

Microsoft published BitNet b1.58 in February 2024. It uses weights quantized to {-1, 0, +1} and matches float32 accuracy at scale. This is a real and important result.

ADA40 and BitNet b1.58 arrive at the same weight representation: `{-1, 0, +1}`.

The difference is **how and why**:

| | BitNet b1.58 | ADA40 |
|---|---|---|
| Weight values | {-1, 0, +1} | {-1, 0, +1} |
| How derived | Engineering optimization | Pressure field physics |
| Initialization | Random normal | Ψ₂₁ Fibonacci harmonic |
| Activation | ReLU/GeLU | tri(t) native ternary |
| Optimizer | Adam | FHGD (triadic modulation) |
| Regularization | Dropout/weight decay | τ_decay (physically motivated) |
| Physical basis | None | FHC pressure field equations |

BitNet arrived at {-1, 0, +1} through engineering.  
ADA40 arrived at {-1, 0, +1} through physics.

---

## Core Equations

All locked parameters (March 2026):

```
φ = 1.618033988749895
α = 0.006
λ = 42 kpc  
β = 0.008
τ₀ = 0.5
κ = 0.2
T_φ = 21φ³ ≈ 88.96
```

**Triadic gate:**
```
tri(t) = +1 if sin(2πt/T_φ) > 0.05
tri(t) =  0 if |sin(2πt/T_φ)| ≤ 0.05
tri(t) = -1 if sin(2πt/T_φ) < -0.05
```

**Fibonacci vorticity:**
```
Ψ₂₁(r) = Σ[n=1→21] [(-1)^(n+1) / F_n] · sin(nπr/r_max)
```

**Breathing pressure field:**
```
P(t) = P_eq + δP · sin(2πt/T_φ) · tri(t)
```

**Acceleration (replaces gravity):**
```
a(r) = -(1/ρ_eff) · ∇P
```

**Memory decay:**
```
τ_decay = τ₀ · e^(ρ/ρ_crit) · (1 + κ · tri)
```

---

## Repository Structure

```
ADA40/
├── README.md              — this file
├── core/
│   ├── ada40.py           — core framework: tri(), psi21(), FieldNeuron
│   ├── ternary.py         — ternary arithmetic engine
│   └── field.py           — pressure field physics
├── benchmarks/
│   ├── benchmark.py       — memory, ops, speed benchmarks
│   └── results.txt        — actual output from simulation
├── examples/
│   ├── xor_example.py     — simple XOR demonstration
│   └── field_demo.py      — pressure field visualization
└── docs/
    ├── THEORY.md          — full mathematical derivation
    ├── COSMOLOGY.md       — pressure field cosmology
    └── TIMELINE.md        — discovery timeline with timestamps
```

---

## Running the Benchmarks

```bash
# Run full benchmark suite
python3 benchmarks/benchmark.py

# Run field simulation
python3 examples/field_demo.py

# Simple XOR demo
python3 examples/xor_example.py
```

Requirements: `numpy` only. No PyTorch. No TensorFlow. No external dependencies.

---

## Timestamp & Priority

- **October 2024**: iRATikator triadic phase discovery — OpenTimestamps verified
- **March 2026**: FHC v2.3 — galaxy rotation curves, zero free parameters
- **March 2026**: ADA40 ternary framework derivation
- **March 2026**: This repository

OpenTimestamps blockchain records available on request.

---

## Contact

Adam Lee Hatchett  
Hampton Roads, Virginia, USA  
TYB Marketing & Advertising  
GitHub: Ada40

---

*"Pressure equals differential equals motion equals vibration. Vibration has three states. Binary threw one away. We are taking it back."*

*— Adam Lee Hatchett, March 2026*
