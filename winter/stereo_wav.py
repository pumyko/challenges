import matplotlib.pyplot as plt
from scipy.io import wavfile

# Load the audio file (replace with your actual filename)
sample_rate, data = wavfile.read('/home/neko/Desktop/CTF/winter/ch7.wav')

# If the audio is stereo, take only one channel
if len(data.shape) > 1:
    data = data[:, 0]

# Plot the spectrogram
plt.figure(figsize=(12, 6))
plt.specgram(data, Fs=sample_rate, NFFT=1024, cmap='inferno')
plt.ylabel('Frequency [Hz]')
plt.xlabel('Time [sec]')
plt.colorbar(label='Intensity [dB]')

# Save to an image file to view it
plt.savefig('spectrogram.png', bbox_inches='tight')
print("Saved spectrogram.png")
