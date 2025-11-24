#convolution 

import numpy as np
import matplotlib.pyplot as plt

# ------------------------
# INPUT SIGNALS
# ------------------------
x = np.array([1, 2, 3, 4])       # x[n]
h = np.array([1, -1, 2])         # h[n]

# ------------------------
# MANUAL LINEAR CONVOLUTION
# ------------------------
N = len(x)
M = len(h)
y = np.zeros(N + M - 1)

for n in range(N + M - 1):
    for k in range(N):
        if 0 <= n - k < M:
            y[n] += x[k] * h[n - k]

# ------------------------
# PRINT OUTPUTS
# ------------------------
print("x[n] =", x)
print("h[n] =", h)
print("y[n] = Linear Convolution =", y)

# ------------------------
# PLOTTING
# ------------------------
plt.figure(figsize=(12, 6))

# x[n]
plt.subplot(3, 1, 1)
plt.stem(x)
plt.title("Input Signal x[n]")
plt.xlabel("n")
plt.ylabel("x[n]")

# h[n]
plt.subplot(3, 1, 2)
plt.stem(h)
plt.title("Impulse Response h[n]")
plt.xlabel("n")
plt.ylabel("h[n]")

# y[n]
plt.subplot(3, 1, 3)
plt.stem(y)
plt.title("Linear Convolution y[n]")
plt.xlabel("n")
plt.ylabel("y[n]")

plt.tight_layout()
plt.show()


# cross correlation 
import numpy as np
import matplotlib.pyplot as plt

# ------------------------
# INPUT SIGNALS
# ------------------------
x = np.array([1, 2, 3, 4])
y = np.array([1, -1, 2])

# ------------------------
# MANUAL CROSS-CORRELATION
# r_xy[k] = sum(x[n] * y[n+k])
# ------------------------
Nx = len(x)
Ny = len(y)

# Lag range: -(Ny-1) to (Nx-1)
lags = np.arange(-(Ny-1), Nx)
r_xy = np.zeros(len(lags))

for i, k in enumerate(lags):
    sum_val = 0
    for n in range(Nx):
        if 0 <= n + k < Ny:
            sum_val += x[n] * y[n + k]
    r_xy[i] = sum_val

# ------------------------
# PRINT OUTPUT
# ------------------------
print("x[n] =", x)
print("y[n] =", y)
print("Cross-Correlation r_xy[k] =", r_xy)
print("Lags =", lags)

# ------------------------
# PLOTTING
# ------------------------
plt.figure(figsize=(12, 6))

# x[n]
plt.subplot(3, 1, 1)
plt.stem(x)
plt.title("Signal x[n]")
plt.xlabel("n")

# y[n]
plt.subplot(3, 1, 2)
plt.stem(y)
plt.title("Signal y[n]")
plt.xlabel("n")

# r_xy[k]
plt.subplot(3, 1, 3)
plt.stem(lags, r_xy)
plt.title("Cross-Correlation r_xy[k]")
plt.xlabel("Lag k")

plt.tight_layout()
plt.show()


#auto correlation
import numpy as np
import matplotlib.pyplot as plt

# ------------------------
# INPUT SIGNAL
# ------------------------
x = np.array([2, 1, -1, 3])

# ------------------------
# MANUAL AUTO-CORRELATION
# r_xx[k] = sum(x[n] * x[n+k])
# ------------------------
N = len(x)
lags = np.arange(-(N-1), N)
r_xx = np.zeros(len(lags))

for i, k in enumerate(lags):
    sum_val = 0
    for n in range(N):
        if 0 <= n + k < N:
            sum_val += x[n] * x[n + k]
    r_xx[i] = sum_val

# ------------------------
# PRINT OUTPUT
# ------------------------
print("x[n] =", x)
print("Auto-Correlation r_xx[k] =", r_xx)
print("Lags =", lags)

# ------------------------
# PLOTTING
# ------------------------
plt.figure(figsize=(12, 6))

# x[n]
plt.subplot(2, 1, 1)
plt.stem(x)
plt.title("Signal x[n]")
plt.xlabel("n")

# r_xx[k]
plt.subplot(2, 1, 2)
plt.stem(lags, r_xx)
plt.title("Auto-Correlation r_xx[k]")
plt.xlabel("Lag k")

plt.tight_layout()
plt.show()


