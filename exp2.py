import numpy as np
import matplotlib.pyplot as plt

# ==========================================================
# 1. Complex Exponential Representation
# ==========================================================
n = np.arange(0, 20)
w = 0.2 * np.pi                    # Frequency
x = np.exp(1j * w * n)             # Complex exponential

real_part = np.real(x)
imag_part = np.imag(x)

print("Complex Exponential x[n] = e^(jωn)")
print("Real Part:", real_part)
print("Imaginary Part:", imag_part)

# ==========================================================
# 2. Impulse Response of a Vector
# ==========================================================
h = np.array([1, -2, 3, 4])        # Example system

impulse = np.zeros(10)
impulse[0] = 1                     # δ[n]

imp_response = np.convolve(impulse, h)

print("\nImpulse Response of h:", imp_response)

# ==========================================================
# 3. Step Response of a Vector
# ==========================================================
step = np.ones(10)                 # u[n]

step_response = np.convolve(step, h)

print("\nStep Response of h:", step_response)

# ==========================================================
# 4. Plot Everything
# ==========================================================

plt.figure(figsize=(12, 12))

# ---------- Real Part ----------
plt.subplot(3, 2, 1)
plt.stem(n, real_part)
plt.title("Real Part of Complex Exponential")
plt.xlabel("n")

# ---------- Imaginary Part ----------
plt.subplot(3, 2, 2)
plt.stem(n, imag_part)
plt.title("Imaginary Part of Complex Exponential")
plt.xlabel("n")

# ---------- Impulse Signal ----------
plt.subplot(3, 2, 3)
plt.stem(impulse)
plt.title("Impulse Input δ[n]")

# ---------- Impulse Response ----------
plt.subplot(3, 2, 4)
plt.stem(imp_response)
plt.title("Impulse Response h[n]")

# ---------- Step Input ----------
plt.subplot(3, 2, 5)
plt.stem(step)
plt.title("Step Input u[n]")

# ---------- Step Response ----------
plt.subplot(3, 2, 6)
plt.stem(step_response)
plt.title("Step Response of h")

plt.tight_layout()
plt.show()
