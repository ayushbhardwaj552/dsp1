Code:- unit impulse 
import numpy as np 
import matplotlib.pyplot as plt 
sample_index = np.arange(-10, 11, 1) 
discrete_impulse = np.zeros_like(sample_index) 
discrete_impulse[sample_index == 0] = 1 
 
time_values = np.linspace(-1, 1, 200) 
continuous_impulse = np.where(np.abs(time_values) < 0.01, 
1/0.02, 0) 
 
plt.figure(figsize=(10,4)) 
 
plt.subplot(1,2,1) 
plt.stem(sample_index, discrete_impulse, basefmt=" ", 
label="Discrete Impulse") 
plt.title("Discrete Unit Impulse") 
plt.xlabel("Sample Index → n") 
plt.ylabel("Amplitude → δ[n]") 
plt.legend() 
for i, val in enumerate(discrete_impulse): 
    if val != 0: 
        plt.text(sample_index[i], val+0.05, str(val), 
ha='center') 
 
plt.subplot(1,2,2) 
plt.plot(time_values, continuous_impulse, label="Continuous 
Impulse") 
plt.title("Continuous Unit Impulse (Approximation)") 
plt.xlabel("Time → t") 
plt.ylabel("Amplitude → δ(t)") 
plt.legend() 
for i in range(0, len(time_values), 40): 
    if continuous_impulse[i] != 0: 
        plt.text(time_values[i], continuous_impulse[i]+5, 
str(round(continuous_impulse[i],1)), ha='center') 
 
plt.tight_layout() 
plt.show()


#unit step 
import numpy as np 
import matplotlib.pyplot as plt 
 
sample_index = np.arange(-10, 11, 1) 
discrete_step = np.where(sample_index >= 0, 1, 0) 
 
time_values = np.linspace(-1, 1, 200) 
continuous_step = np.where(time_values >= 0, 1, 0) 
 
plt.figure(figsize=(12,5)) 
 
# Discrete Unit Step 
plt.subplot(1,2,1) 
plt.stem(sample_index, discrete_step, basefmt=" ", 
label="Discrete Step") 
plt.title("Discrete Unit Step") 
plt.xlabel("Sample Index → n") 
plt.ylabel("Amplitude → u[n]") 
plt.xticks(np.arange(-10, 11, 2)) 
plt.yticks([0, 1]) 
plt.axhline(0, color="black", linewidth=0.8) 
plt.axvline(0, color="black", linewidth=0.8) 
plt.legend() 
 
# Continuous Unit Step 
plt.subplot(1,2,2) 
plt.plot(time_values, continuous_step, label="Continuous Step") 
plt.title("Continuous Unit Step") 
plt.xlabel("Time → t") 
plt.ylabel("Amplitude → u(t)") 
plt.xticks(np.arange(-1, 1.1, 0.2)) 
plt.yticks([0, 1]) 
plt.axhline(0, color="black", linewidth=0.8) 
plt.axvline(0, color="black", linewidth=0.8) 
plt.legend() 
plt.tight_layout() 
plt.show() 

# unit ramp
import numpy as np 
import matplotlib.pyplot as plt 
 
sample_index = np.arange(-10, 11, 1) 
discrete_ramp = np.where(sample_index >= 0, sample_index, 0) 
 
time_values = np.linspace(-1, 1, 200) 
continuous_ramp = np.where(time_values >= 0, time_values, 0) 
 
plt.figure(figsize=(12,5)) 
 
plt.subplot(1,2,1) 
plt.stem(sample_index, discrete_ramp, basefmt=" ", 
label="Discrete Ramp") 
plt.title("Discrete Unit Ramp") 
plt.xlabel("Sample Index → n") 
plt.ylabel("Amplitude → r[n]") 
plt.xticks(np.arange(-10, 11, 2)) 
plt.axhline(0, color="black", linewidth=0.8) 
plt.axvline(0, color="black", linewidth=0.8) 
plt.legend() 
for i, val in enumerate(discrete_ramp): 
    if val != 0: 
        plt.text(sample_index[i], val+0.5, str(val), 
ha='center') 
 
plt.subplot(1,2,2) 
plt.plot(time_values, continuous_ramp, label="Continuous Ramp") 
plt.title("Continuous Unit Ramp") 
plt.xlabel("Time → t") 
plt.ylabel("Amplitude → r(t)") 
plt.xticks(np.arange(-1, 1.1, 0.2)) 
plt.axhline(0, color="black", linewidth=0.8) 
plt.axvline(0, color="black", linewidth=0.8) 
plt.legend() 
for i in range(0, len(time_values), 40): 
plt.text(time_values[i], continuous_ramp[i]+0.02, 
str(round(continuous_ramp[i],2)), ha='center') 
plt.tight_layout() 
plt.show() 


# exponentail

import numpy as np 
import matplotlib.pyplot as plt 
sample_index = np.arange(-10, 11, 1) 
alpha_values = [0.3, -0.3] 
 
expo_pos = np.exp(alpha_values[0] * sample_index) 
expo_neg = np.exp(alpha_values[1] * sample_index) 
 
plt.figure(figsize=(10,5)) 
 
plt.stem(sample_index, expo_pos, basefmt=" ", linefmt="b", 
markerfmt="bo", label=r'$\alpha = 0.3$') 
plt.stem(sample_index, expo_neg, basefmt=" ", linefmt="r", 
markerfmt="ro", label=r'$\alpha = -0.3$') 
 
plt.title("Discrete-Time Exponential Signal $x[n] = e^{\\alpha 
n}$") 
plt.xlabel("Sample Index → n") 
plt.ylabel("Amplitude → x[n]") 
plt.xticks(np.arange(-10, 11, 2)) 
plt.axhline(0, color="black", linewidth=0.8) 
plt.axvline(0, color="black", linewidth=0.8) 
plt.legend() 
 
plt.tight_layout() 
plt.show() 

#sine wave 
import numpy as np 
import matplotlib.pyplot as plt 
 
f = 5  # frequency of sine in Hz 
duration = 1  # seconds 
fs_values = [10, 20, 50]  # different sampling frequencies 
 
plt.figure(figsize=(12, 8)) 
 
for i, fs in enumerate(fs_values): 
    n = np.arange(0, duration, 1/fs) 
    sine_wave = np.sin(2 * np.pi * f * n) 
     
    plt.subplot(len(fs_values), 1, i+1) 
    plt.stem(n, sine_wave, basefmt=" ", markerfmt='o', 
linefmt='b', label=f"fs = {fs} Hz") 
    plt.title(f"Discrete-Time Sine Wave (fs = {fs} Hz)") 
    plt.xlabel("Time → t (seconds)") 
    plt.ylabel("Amplitude → x[n]") 
    plt.axhline(0, color="black", linewidth=0.8) 
    plt.axvline(0, color="black", linewidth=0.8) 
    plt.legend() 
    plt.grid(True) 
 
plt.tight_layout() 
plt.show() 

#cosine wave 

import numpy as np 
import matplotlib.pyplot as plt 
f = 5  # frequency of cosine in Hz 
duration = 1  # seconds 
fs_values = [10, 20, 50]  # different sampling frequencies 
plt.figure(figsize=(12, 8)) 
 
for i, fs in enumerate(fs_values): 
    n = np.arange(0, duration, 1/fs) 
    cosine_wave = np.cos(2 * np.pi * f * n) 
     
    plt.subplot(len(fs_values), 1, i+1) 
    plt.stem(n, cosine_wave, basefmt=" ", markerfmt='o', 
linefmt='g', label=f"fs = {fs} Hz") 
    plt.title(f"Discrete-Time Cosine Wave (fs = {fs} Hz)") 
    plt.xlabel("Time → t (seconds)") 
    plt.ylabel("Amplitude → x[n]") 
    plt.axhline(0, color="black", linewidth=0.8) 
    plt.axvline(0, color="black", linewidth=0.8) 
    plt.legend() 
    plt.grid(True) 
 
plt.tight_layout() 
plt.show()

