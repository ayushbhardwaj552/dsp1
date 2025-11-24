# Program 1: Compute z-transform from the 
# given transfer function and its ROC using 
# Python


import numpy as np 
import matplotlib.pyplot as plt 
from sympy import symbols, Poly, simplify 
from sympy.abc import z 
from scipy.signal import tf2zpk 
# --------------------------------------------------------- 
#            
USER INPUT 
# --------------------------------------------------------- 
print("Enter numerator coefficients (space-separated):") 
num = list(map(float, input().split())) 
print("Enter denominator coefficients (space-separated):") 
den = list(map(float, input().split())) 
 
# --------------------------------------------------------- 
#            POLES & ZEROS 
# --------------------------------------------------------- 
zeros, poles, gain = tf2zpk(num, den) 
 
print("\nZEROS:", zeros) 
print("POLES:", poles) 
 
# --------------------------------------------------------- 
#            ROC CALCULATION 
# --------------------------------------------------------- 
max_pole = max(abs(poles)) 
ROC = f"|z| > {round(max_pole, 4)}  (Causal System)" 
 
print("\nRegion of Convergence (ROC):", ROC) 
 
# --------------------------------------------------------- 
#            SYMBOLIC TRANSFER FUNCTION 
# --------------------------------------------------------- 
num_poly = Poly(num, z) 
den_poly = Poly(den, z) 
H_z = simplify(num_poly.as_expr() / den_poly.as_expr()) 
 
print("\nTransfer Function H(z) = ", H_z) 
 
# --------------------------------------------------------- 
#            PLOTTING SECTION 
# --------------------------------------------------------- 
fig = plt.figure(figsize=(12, 10)) 
theta = np.linspace(0, 2*np.pi, 500) 
unit_circle = np.exp(1j * theta) 
 
# --------------------------------------------------------- 
#  SUBPLOT 1 : PLOT ORIGINAL TRANSFER FUNCTION 
# --------------------------------------------------------- 
plt.subplot(2, 2, 1) 
plt.title("Original Transfer Function H(z) on Unit Circle") 
 
# Evaluate numerator, denominator, and TF on unit circle 
num_val = np.polyval(num, unit_circle) 
den_val = np.polyval(den, unit_circle) 
H_val = num_val / den_val 
 
plt.plot(theta, np.abs(num_val), label="|N(z)| Numerator") 
plt.plot(theta, np.abs(den_val), label="|D(z)| Denominator") 
plt.plot(theta, np.abs(H_val), label="|H(z)| Transfer 
Function", linewidth=2) 
 
plt.xlabel("Angle (rad)") 
plt.ylabel("Magnitude") 
plt.grid(True) 
plt.legend() 
 
# --------------------------------------------------------- 
#  SUBPLOT 2 : MAGNITUDE RESPONSE OF Z-TRANSFORM 
# --------------------------------------------------------- 
plt.subplot(2, 2, 2) 
plt.title("Magnitude |H(e^jw)|") 
 
w = np.linspace(0, np.pi, 600) 
jw = np.exp(1j * w) 
H_mag = np.abs(np.polyval(num, jw) / np.polyval(den, jw)) 
 
plt.plot(w, H_mag) 
plt.xlabel("Frequency (rad)") 
plt.ylabel("Magnitude") 
plt.grid(True) 
 
# --------------------------------------------------------- 
#  SUBPLOT 3 : ROC PLOT 
# --------------------------------------------------------- 
plt.subplot(2, 2, 3) 
plt.title("Region of Convergence (ROC)") 
 
roc_circle = max_pole * unit_circle 
 
plt.plot(np.real(roc_circle), np.imag(roc_circle), 
label=f"|z|={max_pole}") 
plt.fill(np.real(roc_circle) * 2, np.imag(roc_circle) * 2, 
alpha=0.1) 
plt.xlabel("Real") 
plt.ylabel("Imag") 
plt.legend() 
plt.grid(True) 
 
# --------------------------------------------------------- 
#  SUBPLOT 4 : POLE-ZERO PLOT 
# --------------------------------------------------------- 
plt.subplot(2, 2, 4) 
plt.title("Pole-Zero Plot") 
 
# Zeros 
plt.scatter(np.real(zeros), np.imag(zeros), marker='o', 
color='blue', label='Zeros') 
 
# Poles 
plt.scatter(np.real(poles), np.imag(poles), marker='x', 
color='red', s=80, label='Poles') 
 
# Unit circle 
plt.plot(np.real(unit_circle), np.imag(unit_circle), 'k--', 
linewidth=1) 
 
plt.axhline(0, color='black', linewidth=0.5) 
plt.axvline(0, color='black', linewidth=0.5) 
plt.xlabel("Real") 
plt.ylabel("Imag") 
plt.legend() 
plt.grid(True) 
# --------------------------------------------------------- 
plt.tight_layout() 
plt.show() 

#  Compute 
# rational z-transform from the given poles 
# and zeros using Python.

import numpy as np 
import matplotlib.pyplot as plt 
from sympy import symbols, simplify, Poly 
from sympy.abc import z 
 
# --------------------------------------------------------- 
#              USER INPUT (POLES & ZEROS) 
# --------------------------------------------------------- 
 
print("Enter zeros (space-separated, use j for imaginary):") 
zero_input = input().split() 
zeros = [complex(val.replace('j','j')) for val in zero_input] 
 
print("Enter poles (space-separated):") 
pole_input = input().split() 
poles = [complex(val.replace('j','j')) for val in pole_input] 
 
print("Enter gain constant K:") 
K = float(input()) 
 
print("\nZeros =", zeros) 
print("Poles =", poles) 
 
# --------------------------------------------------------- 
#              BUILD RATIONAL Z-TRANSFORM 
# --------------------------------------------------------- 
 
# Numerator polynomial = product (z - zero_k) 
num_poly = 1 
for z0 in zeros: 
    num_poly *= (z - z0) 
 
# Denominator polynomial = product (z - pole_k) 
den_poly = 1 
for p0 in poles: 
    den_poly *= (z - p0) 
 
H_z = simplify(K * num_poly / den_poly) 
 
print("\nRational Z-Transform:") 
print("H(z) =", H_z) 
 
# --------------------------------------------------------- 
#              COMPUTE ROC 
# --------------------------------------------------------- 
max_pole = max(abs(p) for p in poles) 
ROC = f"|z| > {round(max_pole, 4)}  (Causal System)" 
 
print("\nRegion of Convergence (ROC):", ROC) 
 
# --------------------------------------------------------- 
#              PLOTTING SECTION 
# --------------------------------------------------------- 
fig = plt.figure(figsize=(12, 10)) 
theta = np.linspace(0, 2*np.pi, 500) 
unit_circle = np.exp(1j * theta) 
 
# Convert symbolic polynomial to numeric coeffs for plotting 
num_coeff = Poly(num_poly.expand(), z).all_coeffs() 
num_coeff = np.array([complex(c) for c in num_coeff], 
dtype=complex) 
 
den_coeff = Poly(den_poly.expand(), z).all_coeffs() 
den_coeff = np.array([complex(c) for c in den_coeff], 
dtype=complex) 
 
# --------------------------------------------------------- 
#  SUBPLOT 1 : ORIGINAL RATIONAL Z-TRANSFORM ON UNIT CIRCLE 
# --------------------------------------------------------- 
plt.subplot(2, 2, 1) 
plt.title("Original Rational Z-Transform on Unit Circle") 
 
num_val = np.polyval(num_coeff, unit_circle) 
den_val = np.polyval(den_coeff, unit_circle) 
H_val = K * num_val / den_val 
 
plt.plot(theta, np.abs(num_val), label="|Numerator|") 
plt.plot(theta, np.abs(den_val), label="|Denominator|") 
plt.plot(theta, np.abs(H_val), label="|H(z)|", linewidth=2) 
 
plt.xlabel("Angle (rad)") 
plt.ylabel("Magnitude") 
plt.grid(True) 
plt.legend() 
 
# --------------------------------------------------------- 
#  SUBPLOT 2 : MAGNITUDE RESPONSE |H(e^jw)| 
# --------------------------------------------------------- 
plt.subplot(2, 2, 2) 
plt.title("Magnitude |H(e^jw)|") 
 
w = np.linspace(0, np.pi, 600) 
jw = np.exp(1j * w) 
H_mag = np.abs(np.polyval(num_coeff, jw) / 
np.polyval(den_coeff, jw)) 
 
plt.plot(w, H_mag) 
plt.xlabel("Frequency (rad)") 
plt.ylabel("Magnitude") 
plt.grid(True) 
 
# --------------------------------------------------------- 
#  SUBPLOT 3 : REGION OF CONVERGENCE PLOT 
# --------------------------------------------------------- 
plt.subplot(2, 2, 3) 
plt.title("Region of Convergence (ROC)") 
 
roc_circle = max_pole * unit_circle 
 
plt.plot(np.real(roc_circle), np.imag(roc_circle), 
label=f"|z|={max_pole}") 
plt.fill(np.real(roc_circle)*2, np.imag(roc_circle)*2, 
alpha=0.15) 
 
plt.xlabel("Real") 
plt.ylabel("Imag") 
plt.grid(True) 
plt.legend() 
 
# --------------------------------------------------------- 
#  SUBPLOT 4 : POLE-ZERO PLOT 
# --------------------------------------------------------- 
plt.subplot(2, 2, 4) 
plt.title("Pole-Zero Plot") 
 
# Plot zeros 
plt.scatter(np.real(zeros), np.imag(zeros), marker='o', 
color='blue', label="Zeros") 
# Plot poles 
plt.scatter(np.real(poles), np.imag(poles), marker='x', 
color='red', s=80, label="Poles") 
 
# Plot unit circle 
plt.plot(np.real(unit_circle), np.imag(unit_circle), 'k--', 
linewidth=1) 
 
plt.axhline(0, color='black') 
plt.axvline(0, color='black') 
plt.grid(True) 
plt.legend() 
plt.xlabel("Real") 
plt.ylabel("Imag") 
 
plt.tight_layout() 
plt.show() 
