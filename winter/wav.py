import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
from scipy.signal import spectrogram

sr, audio = wavfile.read("resonance.wav")

if audio.ndim == 2:
    audio = audio.mean(axis=1)

audio = audio.astype(float)
audio /= np.max(np.abs(audio))

frequencies, times, Sxx = spectrogram(
    audio,
    fs=sr,
    nperseg=4096,
    noverlap=3584
)

Sxx_db = 10 * np.log10(Sxx + 1e-12)

plt.figure(figsize=(18, 7))

plt.pcolormesh(
    times,
    frequencies,
    Sxx_db,
    shading="auto",
    cmap="gray_r",
    vmin=-100,
    vmax=-30
)

plt.ylim(1000, 6500)
plt.xlabel("Time (seconds)")
plt.ylabel("Frequency (Hz)")
plt.title("Hidden Message - Spectrogram")
plt.colorbar(label="Intensity (dB)")

plt.tight_layout()
plt.show()