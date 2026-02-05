# import numpy and matplotlib libraries
import numpy as np
import matplotlib.pyplot as plt

# Use linespace function to define range, add sample data for x values
x = np.linspace(-np.pi, np.pi, 100)

# Use sine function for y values
y = np.sin(x)

# Use plot function for sine graph display
plt.plot(x, y, 'ro')

# Define labels and axis tightness
plt.xlabel('Angle [rad]')
plt.ylabel('sin(x)')
plt.axis('tight')
plt.show()
