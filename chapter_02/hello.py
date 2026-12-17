import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 2*np.pi, 200)
plt.plot(x, np.sin(x))
plt.title("Setup works")
plt.show()