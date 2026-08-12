import numpy as np

a = np.array([1, 2, 3], dtype=float)
b = np.array([4, 5, 6], dtype=float)

print(f"a + b = {a + b}")
print(f"a · b = {np.dot(a, b)}")
print(f"|a| = {np.linalg.norm(a):.4f}")
print(f"cosine = {np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)):.4f}")

W = np.array([[0.1, 0.2, 0.3], [0.4, 0.5, -0.1]])
x = np.array([1.0, 0.5, -0.3])
print(f"W shape: {W.shape}, x shape: {x.shape}")
print(f"Wx = {W @ x}")

A = np.array([[1, 2], [2, 4]])
print(f"Rank of [[1,2],[2,4]]: {np.linalg.matrix_rank(A)}")

a2 = np.array([3, 4])
b2 = np.array([1, 0])
proj = (np.dot(a2, b2) / np.dot(b2, b2)) * b2
print(f"Projection of [3,4] onto [1,0]: {proj}")