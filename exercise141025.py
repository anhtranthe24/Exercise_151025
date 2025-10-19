import numpy as np

#Đặt các vector b1 và b2 làm các cột của ma trận A

A = np.array([[-1, 0],
              [0, 2]])

Q, R = np.linalg.qr(A)

print(A)
print(Q)

u1 = Q[:, 0]
u2 = Q[: , 1]


print(f"vector u1: {u1}")
print(f"Vector u2: {u2}")

