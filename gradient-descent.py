from fractions import Fraction
from math import hypot


def phi(x1, x2):
    return x1**2 - 4*x1*x2 + 6*x2**2 - 3*x1 + x2 - 4


def gradient(x1, x2):
    return 2*x1 - 4*x2 - 3, -4*x1 + 12*x2 + 1


x1 = x2 = Fraction(0)
epsilon = Fraction(1, 1000)
rows = []

g1, g2 = gradient(x1, x2)

while g1**2 + g2**2 >= epsilon**2:
    # Քայլի ճշգրիտ ընտրություն՝ α = (gᵀg) / (gᵀHg)
    alpha = (g1**2 + g2**2) / (2*g1**2 - 8*g1*g2 + 12*g2**2)

    x1 -= alpha * g1
    x2 -= alpha * g2
    g1, g2 = gradient(x1, x2)

    rows.append((len(rows) + 1, alpha, x1, x2))

print(f"{'k':>3} | {'α':>6} | {'x₁':>11} | {'x₂':>11}")
print("-" * 40)

for k, alpha, x1_k, x2_k in rows:
    print(f"{k:>3} | {str(alpha):>6} | {float(x1_k):>11.6f} | {float(x2_k):>11.6f}")

print(f"\nԿանգառ՝ {len(rows)}-րդ քայլում")
print(f"‖∇Φ(x)‖ = {hypot(g1, g2):.6f} < {float(epsilon):.3f}")
print(f"x ≈ ({float(x1):.6f}, {float(x2):.6f})")
print(f"Φ(x) ≈ {float(phi(x1, x2)):.9f}")