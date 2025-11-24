# 5. Linear convolution of two sequences using DFT using MATLAB.  

import numpy as np
import matplotlib.pyplot as plt

# ==========================================================
# 1. Manual DFT
# ==========================================================
def DFT_manual(x):
    N = len(x)
    X = np.zeros(N, dtype=complex)
    for k in range(N):
        for n in range(N):
            X[k] += x[n] * np.exp(-1j * 2 * np.pi * k * n / N)
    return X

# ==========================================================
# 2. Manual IDFT
# ==========================================================
def IDFT_manual(X):
    N = len(X)
    x = np.zeros(N, dtype=complex)
    for n in range(N):
        for k in range(N):
            x[n] += X[k] * np.exp(1j * 2 * np.pi * k * n / N)
    return x / N

# ==========================================================
# 3. Input sequences
# ==========================================================
x = np.array([1, 2, 3])
h = np.array([1, -1, 2])

print("Input sequence x:", x)
print("Input sequence h:", h)

# ==========================================================
# 4. Zero-padding for linear convolution
# ==========================================================
N = len(x) + len(h) - 1
x_padded = np.pad(x, (0, N - len(x)))
h_padded = np.pad(h, (0, N - len(h)))

# ==========================================================
# 5. DFT of both sequences
# ==========================================================
X = DFT_manual(x_padded)
H = DFT_manual(h_padded)

print("\nDFT of x:", X)
print("DFT of h:", H)

# ==========================================================
# 6. Multiply in Frequency Domain
# ==========================================================
Y = X * H
print("\nProduct in Frequency Domain (X * H):", Y)

# ==========================================================
# 7. IDFT to get Linear Convolution
# ==========================================================
y = IDFT_manual(Y)
y_real = np.real(y)

print("\nLinear Convolution using DFT → Multiply → IDFT:")
print(y_real)

# ==========================================================
# 8. Plot results
# ==========================================================
plt.figure(figsize=(12, 8))

plt.subplot(3, 1, 1)
plt.stem(x)
plt.title("Input Sequence x")

plt.subplot(3, 1, 2)
plt.stem(h)
plt.title("Input Sequence h")

plt.subplot(3, 1, 3)
plt.stem(y_real)
plt.title("Linear Convolution (DFT → Multiply → IDFT)")

plt.tight_layout()
plt.show()
