# #  Design a Type -1 
# Chebyshev IIR high-pass filter using 
# PYTHON


import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

# ---------------------------------------------------
# Chebyshev Type-1 High Pass Filter Specifications
# ---------------------------------------------------
rp = 5         # Passband ripple (dB)
rs = 100         # Stopband attenuation (dB)

wp = 0.6        # Passband edge (normalized, 1 = π rad/s)
ws = 0.3        # Stopband edge (normalized)

# ---------------------------------------------------
# Compute Filter Order and Cutoff
# ---------------------------------------------------
N, wc = signal.cheb1ord(wp, ws, rp, rs)

# High-pass Chebyshev Type-I filter
b, a = signal.cheby1(N, rp, wc, btype='high')

# ---------------------------------------------------
# Frequency Response
# ---------------------------------------------------
w, h = signal.freqz(b, a)

# Poles, Zeros
z, p, k = signal.tf2zpk(b, a)

# ---------------------------------------------------
# PRINT OUTPUTS
# ---------------------------------------------------
print("\n=========== CHEBYSHEV TYPE-1 HIGH PASS FILTER ===========")
print("Filter Order:", N)
print("Cutoff Frequency (normalized):", wc)
print("Zeros:", z)
print("Poles:", p)
print("Gain:", k)

# ---------------------------------------------------
# PLOTTING
# ---------------------------------------------------
plt.figure(figsize=(12, 6))

# Magnitude Response
plt.subplot(1, 2, 1)
plt.plot(w/np.pi, 20*np.log10(np.abs(h)))
plt.title("Chebyshev Type-I High Pass Filter")
plt.xlabel("Normalized Frequency (×π rad/sample)")
plt.ylabel("Magnitude (dB)")
plt.grid(True)

# Pole-Zero Plot
plt.subplot(1, 2, 2)
plt.scatter(np.real(z), np.imag(z), marker='o', label='Zeros')
plt.scatter(np.real(p), np.imag(p), marker='x', label='Poles')
plt.axhline(0, color='black')
plt.axvline(0, color='black')
plt.title("Pole-Zero Plot")
plt.xlabel("Real")
plt.ylabel("Imaginary")
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.show()
