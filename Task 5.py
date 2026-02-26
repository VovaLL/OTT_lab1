import numpy as np
import matplotlib.pyplot as plt

# 1. Вихідні дані
raw_bits = "01001100"  # Прямий сигнал (2-бітні пари з вашого прикладу)
encoded_bits = "11101010101100000000"  # Кодований сигнал (20 біт)

def generate_signal(bit_string, samples_per_bit=100):
    """Перетворює рядок бітів у ступінчастий часовий сигнал"""
    signal = []
    for bit in bit_string:
        signal.extend([int(bit)] * samples_per_bit)
    return np.array(signal)

def get_spectrum(signal, sampling_rate):
    """Обчислює амплітудний спектр через FFT"""
    n = len(signal)
    fft_vals = np.abs(np.fft.fft(signal)) / n
    freqs = np.fft.fftfreq(n, d=1/sampling_rate)
    # Беремо тільки позитивні частоти
    return freqs[:n//2], fft_vals[:n//2]

# 2. Параметри часу (однакова тривалість T)
T = 1.0 
samples = 2000
t = np.linspace(0, T, samples)

# Генерація сигналів
# Прямий сигнал (8 біт на час T)
sig_raw = generate_signal(raw_bits, samples // len(raw_bits))
# Кодований сигнал (20 біт на час T)
sig_enc = generate_signal(encoded_bits, samples // len(encoded_bits))

# 3. Розрахунок спектрів
fs = samples / T  # Частота дискретизації
freq_raw, spec_raw = get_spectrum(sig_raw, fs)
freq_enc, spec_enc = get_spectrum(sig_enc, fs)

# 4. Візуалізація
plt.figure(figsize=(12, 8))

# Часові діаграми
plt.subplot(2, 2, 1)
plt.step(t[:len(sig_raw)], sig_raw, where='post', color='blue')
plt.title("Прямий сигнал (Binary)")
plt.grid(True)

plt.subplot(2, 2, 2)
plt.step(t[:len(sig_enc)], sig_enc, where='post', color='green')
plt.title("Кодований сигнал (2B5B)")
plt.grid(True)

# Спектри
plt.subplot(2, 2, 3)
plt.stem(freq_raw[:60], spec_raw[:60], linefmt='b-', markerfmt='bo', basefmt=' ')
plt.title("Спектр прямого сигналу")
plt.xlabel("Частота (Гц)")
plt.ylabel("Амплітуда")

plt.subplot(2, 2, 4)
plt.stem(freq_enc[:60], spec_enc[:60], linefmt='g-', markerfmt='go', basefmt=' ')
plt.title("Спектр кодованого сигналу")
plt.xlabel("Частота (Гц)")

plt.tight_layout()
plt.show()