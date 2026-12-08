import numpy as np


def partitioned_inverse(M, k):
    E = M[:k, :k]
    F = M[:k, k:]
    G = M[k:, :k]
    H = M[k:, k:]

    H_inv = np.linalg.inv(H)
    mbh = E - F @ H_inv @ G
    mbh_inv = np.linalg.inv(mbh)
    
    A = mbh_inv
    B = -mbh_inv @ F @ H_inv
    C = -H_inv @ G @ mbh_inv
    D = H_inv + H_inv @ G @ mbh_inv @ F @ H_inv

    return np.block([
        [A, B],
        [C, D]
    ])

def block_slogdet(M, k):
    E = M[:k, :k]
    F = M[:k, k:]
    G = M[k:, :k]
    H = M[k:, k:]

    mbh = E - F @ np.linalg.inv(H) @ G
    mbhDet = np.linalg.det(mbh)
    Hdet = np.linalg.det(H)

    return [np.sign(mbhDet * Hdet), np.log(abs(mbhDet)) + np.log(abs(Hdet))]


def bordered_inverse(A_inv, b, c):
    A = partitioned_inverse(A_inv, len(A_inv))
    b = b.reshape(-1, 1)
    mat = np.block([
        [A, b],
        [b.T, c]
    ])
    return partitioned_inverse(mat, b.size)
