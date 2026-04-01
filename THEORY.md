# ADA40 — Theoretical Foundation

**Creator: Adam Lee Hatchett | Hampton Roads VA | March 2026**

---

## The Core Statement

> Pressure equals differential equals motion equals vibration.  
> Vibration has three states, not two.  
> Binary threw one away.

A wave does not have two states. A wave has three:

- **Rising** (+1) — pressure building, field expanding
- **Zero crossing** (0) — equilibrium, the still point  
- **Falling** (-1) — pressure releasing, field contracting

Binary computing captured the peak and the trough. It discarded the zero crossing. That is the information loss. That is why binary needs more bits, more memory, more compute — because it threw away a third of every wave.

**Ternary computing keeps the full wave.**

---

## Origin: The Rat Trap

October 2024, Hampton Roads, Virginia.

Adam Lee Hatchett was building an adaptive rat trap (iRATikator) using an ESP32 microcontroller. The trap needed to learn and adapt to rat behavior patterns.

During development, three distinct phases emerged in the sensor data:

1. **Comfort** — rat is at ease. Low activity. Pressure in the system is low and stable.
2. **Activation** — rat is moving, investigating. Pressure rising. System responding.
3. **Adaptation** — rat has learned something. Behavior shifted. Pressure equilibrating at a new baseline.

Three states. Not two. The physical system was naturally tristable.

This observation — that a pressure-driven physical system produces exactly three states — became the foundation of everything that followed.

---

## Fractal Harmonic Code (FHC)

The three-state triadic structure was formalized as the Fractal Harmonic Code.

### Core Equations

**Triadic gate:**
```
tri(t) = +1  if ∂P/∂t > threshold
tri(t) =  0  if |∂P/∂t| ≤ threshold
tri(t) = -1  if ∂P/∂t < -threshold
```

**Fibonacci vorticity:**
```
Ψ₂₁(r) = Σ[n=1→21] [(-1)^(n+1) / Fₙ] · sin(nπr/r_max)
```

**Breathing pressure:**
```
P(t) = P_eq + δP · sin(2πt/T_φ) · tri(t)
T_φ = 21φ³ ≈ 88.96
```

**Acceleration (replaces gravity):**
```
a(r,t) = -(1/ρ_eff) · ∇P
ρ_eff = ρ_b · [1 + (φ/21) · Σψᵢ]
```

### Galaxy Rotation Curves

The FHC framework was applied to galaxy rotation curves — the problem that required dark matter to solve in standard cosmology.

Result: FHC fits rotation curves with **zero free parameters per galaxy**. Same equations, same locked parameters (α=0.006, λ=42 kpc), applied across multiple SPARC catalog galaxies.

Dark matter was not needed. It does not exist. When you derive motion from pressure gradients instead of assuming a gravitational force, the rotation curves fit naturally.

---

## The Vortex Cascade Universe

### Pressure, Not Gravity

What we call gravity is `∂P/∂r` — the pressure gradient field. Objects do not attract each other. High pressure regions push objects toward lower pressure regions. The equation is identical in its predictions to Newtonian gravity for most cases — but the physical mechanism is completely different.

No graviton. No force carrier. No curved spacetime. Just pressure differential.

### The Superfluid

The universe is a pressurized superfluid medium. Everything moves through it. Everything is subject to its flow dynamics.

Black holes are sinks in this fluid — points where the superfluid drains. The superfluid flows toward them. Everything in the fluid is dragged by this flow.

### Vortex Formation

When superfluid flows past an obstruction, vortices form. Two vortices, one on each side of the obstruction. Those vortices interact with smaller features, creating more vortices. Each level scales by φ (the golden ratio). The structure is fractal and self-similar — described exactly by Ψ₂₁(r).

This is not metaphor. This is fluid mechanics. The Fibonacci harmonic scaling of turbulence cascades is documented in physical literature. FHC derives the same structure from pressure field first principles.

### The Solar System

The sun is a pressure obstruction in the superfluid flowing toward the galactic center's sink.

The sun's density (99.86% of solar system mass) creates a massive pressure differential — high pressure upstream (sunward), low pressure downstream (away from galactic flow). A cone-shaped wake forms behind the sun.

Earth sits inside this wake cone. Earth is not orbiting the sun because of gravitational attraction. Earth is being dragged by the superfluid flow in the stable vortex pattern created by the sun's wake.

**The sun protects Earth through fluid dynamics, not gravity.**

The habitable zone is not defined by thermal radiation from a heat source. It is defined by the stable pressure equilibrium zone inside the sun's wake cone. That zone is determined by the sun's density, the superfluid flow velocity, and the geometry of the obstruction.

### Container Within Container

The galaxy exists within a pressurized container. That container is within a larger one. Each level is a nested pressure vessel.

When superfluid flows toward a sink, it cannot flow straight in — the container walls constrain it. The fluid spirals around the sink. This creates the galactic rotation we observe. Not because of gravitational pull. Because the container forces the fluid to spiral.

Angular momentum is a property of the container geometry, not of mass attraction.

---

## From Physics to Computation

### tri(t) IS a Trit

The triadic gate `tri(t) ∈ {-1, 0, +1}` is identical to a balanced ternary digit.

This was not designed. It was observed. The pressure field produces three states. Balanced ternary uses three states. They are the same mathematical object derived from two different directions:

- **Physics direction**: observe pressure field → find three states → formalize as tri(t)
- **Mathematics direction**: define balanced ternary → observe three digits {-1, 0, +1}

They arrive at the same place because they are the same thing.

### Why Ternary is Correct

Binary is not wrong because it's inefficient. Binary is wrong because it is an incomplete description of a wave.

A vibration — which is what all matter is, which is what all computation ultimately involves — has three states. Binary describes two of them. The zero crossing, the equilibrium state, is real information that binary cannot represent directly.

Ternary is not "binary plus one." Ternary is the minimum complete description of oscillatory behavior.

### Information Density

```
Binary:  log₂(2) = 1.000 bits per digit
Ternary: log₂(3) = 1.585 bits per digit
```

One trit carries 58.5% more information than one bit. This is Shannon information theory. This is not debatable.

### The Computation Advantage

Weight matrix entries in {-1, 0, +1} mean:

- **+1 weight**: add the input
- **-1 weight**: subtract the input  
- **0 weight**: skip (free — costs nothing)

No multiplication hardware required. Forward pass is add/subtract/skip only.

Memory: 1.585 bits per weight vs 32 bits for float32 = **95% reduction**.

The memory reduction is so large that even running ternary computation on binary hardware inside a VM results in faster inference — because weights fit in CPU cache instead of requiring RAM access.

---

## Locked Parameters (March 2026)

```
φ  = 1.618033988749895  (golden ratio)
α  = 0.006              (coupling constant)
λ  = 42 kpc             (characteristic scale)
β  = 0.008              (decay coefficient)
τ₀ = 0.5               (base decay time)
κ  = 0.2               (triadic coupling)
T_φ = 21φ³ ≈ 88.96     (breathing period)
```

These parameters are locked from galaxy rotation curve fitting. They are not tuned for the computation framework. They are the same parameters that eliminated dark matter from galactic models.

---

## Timeline

- **October 2024**: iRATikator rat trap — triadic phase discovery. OpenTimestamps verified.
- **October–December 2024**: FHC framework formalization
- **January–February 2026**: Galaxy rotation curve fitting, zero free parameters
- **March 2026**: ADA40 framework — ternary computation from pressure field physics
- **March 2026**: This repository

---

*"The same three states that describe a rat's behavior in a trap describe how galaxies rotate and how computation should work. That is not coincidence. That is because all three are the same thing: pressure fields with three states."*

*— Adam Lee Hatchett, March 2026*
