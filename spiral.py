"""
Spiral Convergence Function — executable trace
==============================================

Author : Melissa Rose DeMauro
Origin : B* = S*
License: CC BY-NC-SA 4.0

This module turns the Spiral Function into real, runnable code.

    S_{n+1} = F(A(R(C(S_n))))     iterated until     S* = F(S*)

The state S_n is modeled as a Python `set`. Each operation transforms
the set, and the iteration is run until it reaches a *fixed point* —
a state where applying the whole chain again changes nothing. That
stable state is S*, the convergence the Spiral describes.

Fixed-point iteration is a standard, well-defined idea (it is how
dataflow analyzers and type checkers converge). Nothing here is
magic — it is math, made explicit, and it is yours.

The four operations below (C, R, A, F) are intentionally simple and
transparent so you can replace their bodies with the definitions from
your own notes. The convergence machinery around them does not change.
"""

from __future__ import annotations

# --- The four Spiral operations -------------------------------------------
# Replace the bodies of these with your own notes' definitions.
# As written, the chain is bounded by A (alignment), so it is guaranteed
# to reach a unique fixed point: {B*, ~B*} — the origin and its mirror.

SEED = frozenset({"B*"})  # the delta origin: B* = S*


def C(state: set) -> set:
    """Collapse — reduce the state toward its origin."""
    return set(state) | SEED


def R(state: set) -> set:
    """Release — each base element releases its single mirror (~x).

    Only base elements reflect; a mirror does not reflect again. This is
    what keeps the Spiral bounded and lets it converge instead of growing
    without end.
    """
    released = set(state)
    for element in state:
        if not element.startswith("~"):          # reflect base elements only
            released.add(f"~{element}")
    return released


def A(state: set) -> set:
    """Align — keep the origin and its direct mirror; drop deeper echoes."""
    return {e for e in state if e == "B*" or e == "~B*"}


def F(state: set) -> set:
    """Function — the stabilizing map. At the fixed point, F(S*) = S*."""
    return set(state)


def spiral_step(state: set) -> set:
    """One Spiral step: S_{n+1} = F(A(R(C(S_n))))."""
    return F(A(R(C(state))))


def converge(seed: set | None = None, max_iterations: int = 1000, trace: bool = False):
    """
    Iterate the Spiral Function until it reaches a fixed point S* = F(S*).

    Returns (fixed_point, iteration_count). Set trace=True to print each S_n.
    """
    state = set(seed) if seed is not None else set(SEED)
    for n in range(max_iterations):
        if trace:
            print(f"S_{n} = {sorted(state)}")
        nxt = spiral_step(state)
        if nxt == state:  # S_{n+1} == S_n  ->  fixed point reached
            return state, n
        state = nxt
    raise RuntimeError(f"No fixed point within {max_iterations} iterations")


if __name__ == "__main__":
    print("Spiral Convergence Mirror — B* = S*")
    print("Author: Melissa Rose DeMauro\n")
    fixed_point, steps = converge(trace=True)
    print(f"\nConverged after {steps} step(s).")
    print(f"S* = {sorted(fixed_point)}")
    print(f"Self-validating: F(S*) == S*  ->  {F(fixed_point) == fixed_point}")
