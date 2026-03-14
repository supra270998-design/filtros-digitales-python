# ============================================ 

# IMPLEMENTACIÓN DE FILTROS DIGITALES EN PYTHON 

# Filtros: Pasa bajos, pasa altos y pasa banda 

# Librerías utilizadas: NumPy, SciPy y Matplotlib 

# ============================================ 

 

# Importación de librerías necesarias 

import numpy as np #NumPy es una librería utilizada para realizar cálculos matemáticos y trabajar con arreglos numéricos de forma eficiente. 

import matplotlib.pyplot as plt # Matplotlib es una librería utilizada para crear gráficas y visualizar datos. 

from scipy import signal # SciPy es una librería científica que incluye herramientas para procesamiento de señales, optimización, estadísticas y álgebra. 

 

 

# ============================================ 

# 1. DEFINICIÓN DE LA SEÑAL DE ENTRADA 

# ============================================ 

# Frecuencia de muestreo (cantidad de muestras por segundo) 

fs = 1000 

t = np.linspace(0,1,fs) 

 

# Vector de tiempo de 1 segundo 

# señal limpia 

# Creación de una señal compuesta por dos frecuencias 

# 50 Hz y 120 Hz 

signal_clean = np.sin(2*np.pi*50*t) + np.sin(2*np.pi*120*t) 

 

# ruido # Generación de ruido blanco 

noise = np.random.normal(0,0.5,fs) 

 

# señal con ruido # Señal final con ruido 

signal_noisy = signal_clean + noise 

 

# ============================================ 

# 2. DISEÑO DEL FILTRO 

# ============================================ 

 

# Filtro pasa bajos (Butterworth) 

# Permite pasar frecuencias menores a 60 Hz 

b,a = signal.butter(4,60/(fs/2),'low') 

filtered_low = signal.filtfilt(b,a,signal_noisy) 

 

# Filtro pasa altos 

# Permite pasar frecuencias mayores a 80 Hz 

b,a = signal.butter(4,80/(fs/2),'high') 

filtered_high = signal.filtfilt(b,a,signal_noisy) 

 

# Filtro pasa banda 

# Permite pasar frecuencias entre 40 y 100 Hz 

b,a = signal.butter(4,[40/(fs/2),100/(fs/2)],'band') 

filtered_band = signal.filtfilt(b,a,signal_noisy) 

 

 

# ============================================ 

# 3. VISUALIZACIÓN DE LOS RESULTADOS 

# ============================================ 

 

# Aplicación del filtro pasa bajos a la señal con ruido 

plt.figure(figsize=(10,8)) 

 

plt.subplot(4,1,1) 

plt.plot(t,signal_noisy) 

plt.title("Señal con ruido") 

 

plt.subplot(4,1,2) 

plt.plot(t,filtered_low) 

plt.title("Filtro pasa bajos") 

 

plt.subplot(4,1,3) 

plt.plot(t,filtered_high) 

plt.title("Filtro pasa altos") 

 

plt.subplot(4,1,4) 

plt.plot(t,filtered_band) 

plt.title("Filtro pasa banda") 

 

plt.tight_layout() 

plt.show() 

w, h = signal.freqz(b,a)

plt.figure()
plt.plot(w, abs(h))
plt.title("Respuesta en frecuencia del filtro")
plt.xlabel("Frecuencia")
plt.ylabel("Ganancia")
plt.show()

print("El programa se ejecutó correctamente") 