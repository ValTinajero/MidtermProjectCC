import numpy as np

TOL = 1e-10

def kron(*matrices):

    out = np.array([[1]], dtype = complex)
    
    for M in matrices:
        
        out = np.kron(out, M)
        
    return out

def toffoli_3qubits():

    T = np.eye(8, dtype = complex)
    
    T[6, 6] = 0
    T[7, 7] = 0
    T[6, 7] = 1
    T[7, 6] = 1
    
    return T

def double_controlled_U_on_q2(U):

    G = np.eye(8, dtype = complex)
    G[6:8, 6:8] = U
    
    return G

I = np.eye(2, dtype = complex)
X = np.array([[0, 1], [1, 0]], dtype = complex)
Z = np.array([[1,  0], [0, -1]], dtype = complex)
H = (1 / np.sqrt(2))*np.array([[1,  1], [1, -1]], dtype = complex)

XZ = X @ Z

T = toffoli_3qubits()

H_q2 = kron(I, I, H)

XZ_q2 = kron(I, I, XZ)
Lambda2_XZ = double_controlled_U_on_q2(XZ_q2[6:8, 6:8])  

U_seq = T @ H_q2 @ T @ H_q2
diff = np.max(np.abs(U_seq - Lambda2_XZ))

print("Máxima diferencia entre matrices:", diff)
print("¿Son casi iguales?", diff < TOL)
