import matplotlib.pyplot as plt

# Capacitive Load data
capacitive_current = [0.18, 0.41, 0.63, 0.83]
capacitive_voltage = [222.28, 231.10, 238.60, 243.06]

# Plot
plt.figure(figsize=(6, 5))
plt.plot(capacitive_current, capacitive_voltage, marker='o', color='red')
plt.title("Capacitive Load")
plt.xlabel("Load Current (A)")
plt.ylabel("Terminal Voltage (V)")
plt.grid(True)
plt.tight_layout()
plt.show()
