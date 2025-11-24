import numpy as np
import matplotlib.pyplot as plt

# ----------------------------------------------------------
# INPUT SEQUENCES
# ----------------------------------------------------------
x = np.array([1, 2, 3, 4])
h = np.array([4, 3, 2, 1])

print("Input Sequence x[n] =", x)
print("Impulse Response h[n] =", h)

# ----------------------------------------------------------
# MANUAL LINEAR CONVOLUTION
# ----------------------------------------------------------
N = len(x)
M = len(h)
L = N + M - 1

y_linear = np.zeros(L)

for n in range(L):
    for k in range(N):
        if 0 <= (n - k) < M:
            y_linear[n] += x[k] * h[n - k]

print("\nLinear Convolution y[n] =", y_linear)

# ----------------------------------------------------------
# MANUAL CIRCULAR CONVOLUTION
# ----------------------------------------------------------
# Make both sequences SAME LENGTH by padding zeros
P = max(N, M)
x_c = np.pad(x, (0, P - N))
h_c = np.pad(h, (0, P - M))

y_circular = np.zeros(P)

for n in range(P):
    for k in range(P):
        y_circular[n] += x_c[k] * h_c[(n - k) % P]

print("\nCircular Convolution yc[n] =", y_circular)

# ----------------------------------------------------------
# PLOTTING
# ----------------------------------------------------------
plt.figure(figsize=(14, 10))

# Plot x[n]
plt.subplot(2, 2, 1)
plt.stem(x)
plt.title("Input Signal x[n]")
plt.xlabel("n")
plt.ylabel("Amplitude")
plt.grid(True)

# Plot h[n]
plt.subplot(2, 2, 2)
plt.stem(h)
plt.title("Signal h[n]")
plt.xlabel("n")
plt.ylabel("Amplitude")
plt.grid(True)

# Plot linear convolution
plt.subplot(2, 2, 3)
plt.stem(y_linear)
plt.title("Linear Convolution y[n]")
plt.xlabel("n")
plt.ylabel("Amplitude")
plt.grid(True)

# Plot circular convolution
plt.subplot(2, 2, 4)
plt.stem(y_circular)
plt.title("Circular Convolution yc[n]")
plt.xlabel("n")
plt.ylabel("Amplitude")
plt.grid(True)

plt.tight_layout()
plt.show()
