"""Python
Nathaniel Lehman
Unit 14 Graphing a Equation
8/6/25
"""

import numpy as np
import matplotlib.pyplot as plt

a = 0
b = 0.2

theta = np.linspace(0, 10 * np.pi, 1000)

r = a + b * theta

x = r * np.cos(theta)
y = r * np.sin(theta)

plt.style.use('dark_background')
plt.figure(figsize=(6,6))
plt.plot(x,y,color = 'green')
plt.title('Spiral')
plt.axis('equal')
plt.grid(False)

plt.show()