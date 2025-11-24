
# 4. Compute DFT and IDFT of a given sequence using MATLAB.  

import numpy as np
import matplotlib.pyplot as plt

# ==========================================================
# 1. Manual DFT Function (No FFT)
# ==========================================================
def DFT_manual(x):
    N = len(x)
    X = np.zeros(N, dtype=complex)
    for k in range(N):
        for n in range(N):
            X[k] += x[n] * np.exp(-1j * 2 * np.pi * k * n / N)
    return X

# ==========================================================
# 2. Manual IDFT Function (No FFT)
# ==========================================================
def IDFT_manual(X):
    N = len(X)
    x = np.zeros(N, dtype=complex)
    for n in range(N):
        for k in range(N):
            x[n] += X[k] * np.exp(1j * 2 * np.pi * k * n / N)
    return x / N

# ==========================================================
# 3. Define input signals
# ==========================================================
x1 = np.array([1, 2, 3, 4])
x2 = np.array([2, 0, -1, 1])

print("Input Signal x1:", x1)
print("Input Signal x2:", x2)

# ==========================================================
# 4. Compute DFT (manual)
# ==========================================================
X1_manual = DFT_manual(x1)
X2_manual = DFT_manual(x2)

print("\nManual DFT of x1:", X1_manual)
print("Manual DFT of x2:", X2_manual)

# ==========================================================
# 5. Compute IDFT (manual)
# ==========================================================
x1_idft_manual = IDFT_manual(X1_manual)
x2_idft_manual = IDFT_manual(X2_manual)

print("\nManual IDFT of x1:", x1_idft_manual)
print("Manual IDFT of x2:", x2_idft_manual)

# ==========================================================
# 6. Compute DFT & IDFT using FFT
# ==========================================================
X1_fft = np.fft.fft(x1)
X2_fft = np.fft.fft(x2)

x1_idft_fft = np.fft.ifft(X1_fft)
x2_idft_fft = np.fft.ifft(X2_fft)

print("\nFFT DFT of x1:", X1_fft)
print("FFT DFT of x2:", X2_fft)

print("\nFFT IDFT of x1:", x1_idft_fft)
print("FFT IDFT of x2:", x2_idft_fft)

# ==========================================================
# 7. Plot results
# ==========================================================
plt.figure(figsize=(14, 12))

# ----- Input Signals -----
plt.subplot(3, 2, 1)
plt.stem(x1)
plt.title("Input Signal x1")

plt.subplot(3, 2, 2)
plt.stem(x2)
plt.title("Input Signal x2")

# ----- Manual DFT -----
plt.subplot(3, 2, 3)
plt.stem(np.abs(X1_manual))
plt.title("Manual DFT Magnitude of x1")

plt.subplot(3, 2, 4)
plt.stem(np.abs(X2_manual))
plt.title("Manual DFT Magnitude of x2")

# ----- Manual IDFT -----
plt.subplot(3, 2, 5)
plt.stem(np.real(x1_idft_manual))
plt.title("Manual IDFT (Recovered) of x1")

plt.subplot(3, 2, 6)
plt.stem(np.real(x2_idft_manual))
plt.title("Manual IDFT (Recovered) of x2")

plt.tight_layout()
plt.show()

# ==========================================================
# Optional: FFT Figures
# ==========================================================
plt.figure(figsize=(14, 12))

# ----- FFT DFT -----
plt.subplot(2, 2, 1)
plt.stem(np.abs(X1_fft))
plt.title("FFT DFT Magnitude of x1")

plt.subplot(2, 2, 2)
plt.stem(np.abs(X2_fft))
plt.title("FFT DFT Magnitude of x2")

# ----- FFT IDFT -----
plt.subplot(2, 2, 3)
plt.stem(np.real(x1_idft_fft))
plt.title("FFT IDFT (Recovered) of x1")

plt.subplot(2, 2, 4)
plt.stem(np.real(x2_idft_fft))
plt.title("FFT IDFT (Recovered) of x2")

plt.tight_layout()
plt.show()
