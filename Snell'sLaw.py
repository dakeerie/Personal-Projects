import numpy as np
import matplotlib.pyplot as plt

incidence = np.array([0, 10, 20, 30, 40, 50])
refraction = np.array(([0, 7, 14, 20, 26, 33], [0, 6, 13, 19, 25, 30], [0, 6, 13, 19, 25, 31], [0, 7, 13, 19, 26, 31]))
print(refraction)
average_refraction = np.array([0, 6.5, 13.25, 19.25, 25.50, 31.25])
sini = np.sin(np.deg2rad(incidence))
sinr = np.sin(np.deg2rad(average_refraction))

plt.figure()
plt.scatter(sini, sinr)
plt.xlabel(r'$\sin(i)$')
plt.ylabel(r'$\sin(r)$')
plt.grid()
plt.show()

n = sini/sinr
print("Values:", n)
print(f"Mean: {np.mean(n[1:]):.3f} with random uncertainty +- {(np.max(n[1:]) - np.min(n[1:]))/5:.3f}. 4.6% is {4.6/100*np.mean(n[1:])}")
