import numpy as np

x = np.array([0.05, 0.10])

w1 = np.random.uniform(-0.5, 0.5, (2,2))   
w2 = np.random.uniform(-0.5, 0.5, (2,2))   


b1 = 0.5
b2 = 0.7

h = np.tanh(np.dot(x, w1) + b1)


y = np.tanh(np.dot(h, w2) + b2)

print("Hidden layer:", h)
print("Output:", y)