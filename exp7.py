# Compute partial fraction 
# expansion of rational z-transform using 
# Python. 


import numpy as np
from scipy.signal import residuez

# -----------------------------------------------------
#      GIVEN RATIONAL Z-TRANSFORM  H(z) = B(z)/A(z)
# -----------------------------------------------------
# Example:
# H(z) = (1 + 2z^-1 + z^-2) / (1 - 0.5z^-1 - 0.25z^-2)

b = np.array([1, 2, 1])          # Numerator coefficients B(z)
a = np.array([1, -0.5, -0.25])   # Denominator coefficients A(z)

print("\n==============================================")
print("     INPUT TRANSFER FUNCTION H(z)")
print("==============================================")
print("B(z) numerator:", b)
print("A(z) denominator:", a)

# -----------------------------------------------------
#       PARTIAL FRACTION EXPANSION (PFE)
# -----------------------------------------------------
r, p, k = residuez(b, a)

print("\n==============================================")
print("     PARTIAL FRACTION EXPANSION (PFE)")
print("==============================================")
print("Residues (r):", r)
print("Poles (p):   ", p)
print("Direct Terms (k):", k)

print("\n--- PFE Form ---")
for i in range(len(r)):
    print(f"H{i}(z) = {r[i]} / (1 - {p[i]} z^-1)")

if len(k) > 0:
    print("\n+ Direct Polynomial Term:")
    print(k)

# -----------------------------------------------------
#        INVERSE Z-TRANSFORM (TIME DOMAIN)
# -----------------------------------------------------
# x[n] = sum( r_i * (p_i)^n * u[n] )

N = 10  # number of samples to generate
n = np.arange(N)
x = np.zeros(N, dtype=complex)

for i in range(len(r)):
    x += r[i] * (p[i] ** n)

print("\n==============================================")
print("     INVERSE Z-TRANSFORM  x[n]")
print("==============================================")
print("n =", n)
print("x[n] =", np.round(x.real, 4))    # print real part (imag ≈ 0)

print("\nGenerated 10 samples of x[n] from H(z).")
