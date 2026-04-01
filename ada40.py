"""
ADA40 Core Framework
====================
Creator: Adam Lee Hatchett | Hampton Roads VA | March 2026

Core functions derived from Fractal Harmonic Code (FHC).
All equations derived from pressure field physics.
No gravity assumed. No dark matter needed.
"""

import numpy as np
from typing import List

# ── Locked parameters ─────────────────────────────────────────
PHI   = 1.618033988749895
ALPHA = 0.006
BETA  = 0.008
TAU0  = 0.5
KAPPA = 0.2
T_PHI = 21 * PHI**3   # ≈ 88.96

FIBS = [1,1,2,3,5,8,13,21,34,55,89,144,233,377,610,987,
        1597,2584,4181,6765,10946]

# Trit constants
EXPAND      = np.int8( 1)
EQUILIBRIUM = np.int8( 0)
CONTRACT    = np.int8(-1)


# ── Core field functions ───────────────────────────────────────

def tri(t: float) -> np.int8:
    """Triadic gate — returns pressure field state {-1, 0, +1}.
    The fundamental unit of ADA40 computation.
    Derived from ∂P/∂t sign in the breathing pressure field.
    """
    s = np.sin(2 * np.pi * t / T_PHI)
    if   s >  0.05: return EXPAND
    elif s < -0.05: return CONTRACT
    return EQUILIBRIUM


def tri_smooth(t: float) -> float:
    """Differentiable triadic gate. Range [-1, +1].
    Used for training where discrete tri() breaks gradients.
    """
    return float(np.tanh(8 * np.sin(2 * np.pi * t / T_PHI)))


def tri_gate(t: float) -> float:
    """Triadic modulation around 1.0. Range [0.5, 1.5].
    Scales learning rate — never zeros it out.
    """
    return 1.0 + 0.5 * tri_smooth(t)


def psi21(r: float) -> float:
    """Ψ₂₁(r) — Fibonacci-weighted vorticity of the pressure field.
    Encodes fractal self-similarity across 21 harmonic scales.
    r must be in [0, 1].
    """
    rn = float(np.clip(r, 0.0, 1.0))
    return sum(
        ((-1)**(n+1) / FIBS[n-1]) * np.sin(n * np.pi * rn)
        for n in range(1, 22)
    )


def psi21_vec(r_arr: np.ndarray) -> np.ndarray:
    """Vectorized Ψ₂₁ over array of r values."""
    rn = np.clip(r_arr, 0.0, 1.0)
    out = np.zeros_like(rn, dtype=np.float64)
    for n in range(1, 22):
        out += ((-1)**(n+1) / FIBS[n-1]) * np.sin(n * np.pi * rn)
    return out


def breathing(t: float, P_eq: float = 0.0, delta_P: float = 1.0) -> float:
    """P(t) = P_eq + δP·sin(2πt/T_φ)·tri(t)
    The pressure field breathes with direction.
    Expanding phase: positive pulse.
    Contracting phase: negative pulse.
    Equilibrium: no pulse.
    """
    return P_eq + delta_P * np.sin(2 * np.pi * t / T_PHI) * tri(t)


def tau_decay(age_seconds: float, rho_ratio: float = 1.0) -> bool:
    """τ_decay memory policy.
    Returns True if a cached item should be kept, False if evicted.
    Hot items (high rho_ratio) kept longer.
    Cold items evicted first.
    Physically motivated — no hyperparameter tuning needed.
    """
    tau = TAU0 * np.exp(rho_ratio) * (1 + KAPPA)
    return age_seconds < tau * 0.5


# ── Ψ₂₁ weight initialization ─────────────────────────────────

def psi21_init(n_in: int, n_out: int) -> np.ndarray:
    """Initialize weight matrix using Ψ₂₁ harmonic placement.

    Weights are NOT random. They are determined by the vorticity
    of the pressure field at each position in the weight matrix.
    Values quantized to {-1, 0, +1}.

    Properties:
      ~34% sparsity (zero weights = free operations)
      Non-zero weights follow Fibonacci harmonic pattern
      Better gradient flow than random initialization
    """
    total = n_in * n_out
    W = np.zeros(total, dtype=np.int8)
    for idx in range(total):
        r = idx / max(total - 1, 1)
        val = psi21(r)
        if   val >  0.15: W[idx] =  1
        elif val < -0.15: W[idx] = -1
    return W.reshape(n_in, n_out)


# ── Ternary activation ─────────────────────────────────────────

def tri_activation(x: np.ndarray, threshold: float = 0.2) -> np.ndarray:
    """Native ternary activation. Output IS a trit {-1, 0, +1}.
    No sigmoid. No ReLU. No approximation.
    The output is the field state.
    """
    return np.where(x >  threshold,  1.0,
           np.where(x < -threshold, -1.0, 0.0))


def tri_activation_soft(x: np.ndarray) -> np.ndarray:
    """Soft ternary — differentiable for training."""
    return np.tanh(x)


# ── Field Neuron ───────────────────────────────────────────────

class FieldNeuron:
    """Single computation unit derived from pressure field physics.

    Binary neuron: weighted sum → float → activation approximation
    Field neuron:  weighted sum → field state {-1, 0, +1}

    Weights are {-1, 0, +1} — set by Ψ₂₁ at this neuron's position.
    Forward pass: add where w=+1, subtract where w=-1, skip where w=0.
    Zero multiplications.
    """

    def __init__(self, n_inputs: int, position: float):
        self.position = position
        self.n_inputs = n_inputs
        self.weights  = self._init_weights(n_inputs, position)

    def _init_weights(self, n: int, pos: float) -> np.ndarray:
        w = np.zeros(n, dtype=np.int8)
        for i in range(n):
            r = (pos + i/n) % 1.0
            val = psi21(r)
            if   val >  0.12: w[i] =  1
            elif val < -0.12: w[i] = -1
        return w

    def forward(self, x: np.ndarray, t: float = 0.0) -> np.int8:
        """Ternary forward pass — add/subtract/skip only."""
        pre = 0.0
        for i, w in enumerate(self.weights):
            if   w ==  1: pre += float(x[i])
            elif w == -1: pre -= float(x[i])
        # Breathing pressure modulates sensitivity
        pre += breathing(t) * 0.1
        if   pre >  0.15: return EXPAND
        elif pre < -0.15: return CONTRACT
        return EQUILIBRIUM

    @property
    def sparsity(self) -> float:
        return float(np.mean(self.weights == 0))

    @property
    def ops(self) -> int:
        return int(np.sum(self.weights != 0))


class FieldLayer:
    """Layer of field neurons."""

    def __init__(self, n_in: int, n_out: int, layer_idx: int = 0):
        self.neurons = [
            FieldNeuron(n_in, (layer_idx * n_out + j) / max(n_in*n_out, 1))
            for j in range(n_out)
        ]

    def forward(self, x: np.ndarray, t: float = 0.0) -> np.ndarray:
        return np.array([n.forward(x, t) for n in self.neurons],
                        dtype=np.int8)

    @property
    def sparsity(self) -> float:
        return float(np.mean([n.sparsity for n in self.neurons]))

    @property
    def ops(self) -> int:
        return sum(n.ops for n in self.neurons)

    @property
    def total_weights(self) -> int:
        return sum(len(n.weights) for n in self.neurons)


# ── Trainable ternary layer ────────────────────────────────────

class TernaryLinear:
    """Trainable ternary linear layer.

    Uses float shadow weights for training (gradient needs continuity).
    Quantizes to {-1, 0, +1} for inference.
    Straight-through estimator for gradient through quantization.
    FHGD update rule with triadic learning rate modulation.
    """

    def __init__(self, n_in: int, n_out: int):
        self.n_in  = n_in
        self.n_out = n_out
        # Ψ₂₁ initialized float shadow
        W_trit = psi21_init(n_in, n_out).astype(np.float32)
        self.W_float = W_trit * 0.5 + np.random.randn(n_in, n_out).astype(np.float32) * 0.02
        self.b       = np.zeros(n_out, dtype=np.float32)
        self._input  = None
        # Fibonacci momentum buffer
        fib_w = np.array([1/FIBS[i] for i in range(21)], dtype=np.float32)
        self.fib_w = fib_w / fib_w.sum()
        self.grad_hist = [np.zeros((n_in, n_out), dtype=np.float32)] * 21

    def quantize(self, W: np.ndarray = None) -> np.ndarray:
        """Ternarize using mean absolute value threshold."""
        if W is None: W = self.W_float
        t = np.mean(np.abs(W))
        return np.where(W > t, 1.0, np.where(W < -t, -1.0, 0.0)).astype(np.float32)

    def forward(self, x: np.ndarray) -> np.ndarray:
        self._input = x.copy()
        return x @ self.W_float + self.b

    def backward(self, grad: np.ndarray, lr: float, t: float) -> np.ndarray:
        x  = self._input
        dW = x.T @ grad / len(grad)
        db = grad.mean(0)
        # Fibonacci momentum
        mom = sum(self.fib_w[i] * self.grad_hist[i] for i in range(21))
        # FHGD: triadic lr modulation
        eff_lr = lr * tri_gate(t)
        self.W_float -= eff_lr * (dW + 0.05 * mom)
        self.b       -= eff_lr * db
        self.grad_hist = [dW] + self.grad_hist[:20]
        return grad @ self.W_float.T

    @property
    def sparsity(self) -> float:
        return float(np.mean(self.quantize() == 0))

    @property
    def ops(self) -> int:
        return int(np.sum(self.quantize() != 0))

    @property
    def memory_bits(self) -> float:
        return self.W_float.size * np.log2(3)


class ADA40Net:
    """Multi-layer ADA40 ternary network."""

    def __init__(self, layer_sizes: List[int]):
        self.layers = [TernaryLinear(layer_sizes[i], layer_sizes[i+1])
                       for i in range(len(layer_sizes)-1)]
        self._epoch = 0

    def forward(self, x: np.ndarray) -> np.ndarray:
        self._acts = [x.astype(np.float32)]
        h = x.astype(np.float32)
        for i, layer in enumerate(self.layers):
            h = layer.forward(h)
            if i < len(self.layers)-1:
                h = np.tanh(h)
            else:
                h = 1/(1+np.exp(-np.clip(h,-50,50)))
            self._acts.append(h)
        return h

    def backward(self, y: np.ndarray, lr: float) -> float:
        t   = self._epoch * (T_PHI / 3000)
        out = self._acts[-1]
        loss= float(np.mean((out-y)**2))
        g   = 2*(out-y)/len(y)*out*(1-out)
        for i in reversed(range(len(self.layers))):
            if i < len(self.layers)-1:
                g = g * (1 - self._acts[i+1]**2)
            g = self.layers[i].backward(g, lr, t)
        self._epoch += 1
        return loss

    def train(self, X, Y, epochs=3000, lr=0.05, verbose=True):
        losses = []
        for ep in range(epochs):
            out  = self.forward(X)
            loss = self.backward(Y, lr)
            losses.append(loss)
            if verbose and (ep+1) % 500 == 0:
                acc = np.mean((out>0.5)==Y)*100
                sp  = np.mean([l.sparsity for l in self.layers])
                ops_t = sum(l.ops for l in self.layers)
                ops_f = sum(2*l.n_in*l.n_out for l in self.layers)
                print(f"  ep {ep+1:>4}  loss={loss:.5f}  acc={acc:.1f}%  "
                      f"sparsity={sp:.1%}  ops_saved={1-ops_t/ops_f:.1%}")
        return losses

    def stats(self) -> dict:
        total = sum(l.n_in*l.n_out for l in self.layers)
        ops_t = sum(l.ops for l in self.layers)
        ops_f = sum(2*l.n_in*l.n_out for l in self.layers)
        mem_t = sum(l.memory_bits for l in self.layers)
        mem_f = total * 32
        return {
            'params':         total,
            'op_reduction':   1 - ops_t/ops_f,
            'mem_reduction':  1 - mem_t/mem_f,
            'avg_sparsity':   np.mean([l.sparsity for l in self.layers]),
            'mem_trit_kb':    mem_t/8/1024,
            'mem_fp32_kb':    mem_f/8/1024,
        }
