#Functions to measure postural sway
import numpy as np
from scipy.signal import butter, filtfilt

FS = 100  # sampling rate (Hz)

def lowpass(signal, cutoff=5):
    #4th-order Butterworth low-pass filter without time lag.
    b, a = butter(4, cutoff / (FS / 2))
    return filtfilt(b, a, signal)

def mean_speed(trial):
    #Mean speed of the centre of pressure (cm/s) in one trial.
    x = lowpass(trial["cop_x"])
    y = lowpass(trial["cop_y"])
    return np.mean(np.hypot(np.diff(x), np.diff(y)) * FS)