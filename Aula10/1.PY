from scipy import signal
import matplotlib.pyplot as plt
import numpy as np
from scipy.fftpack import fft

# Número de pontos
N = 64
# Frequência de amostragem
Fs = 100
T = 1.0 / Fs
# Array de tempo
t = np.linspace(0.0, N*T, N)

# Função f(t)
f = 5 + 4 * np.cos(2*np.pi*12.5*t) + 10 * np.cos(2*np.pi*25*t)

# Resultado usando FFT
f_fft = fft(f)

# Frequências correspondentes para metade dos pontos (N//2)
xf = np.linspace(0.0, 1.0/(2.0*T), N//2)

# Plotando o domínio do tempo
plt.subplot(2, 1, 1)
plt.plot(t, f)
plt.title('Sinal no domínio do tempo')
plt.xlabel('Tempo [s]')
plt.ylabel('Amplitude')

# Plotando o domínio da frequência
plt.subplot(2, 1, 2)
plt.plot(xf, 2.0/N * np.abs(f_fft[:N//2]))
plt.title('Transformada de Fourier')
plt.xlabel('Frequência [Hz]')
plt.ylabel('Amplitude')

plt.tight_layout()
plt.show()
