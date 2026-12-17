import numpy as np

def woodbury_solve(sigma_diag, X, B):
    Dinv_B = B / sigma_diag if B.ndim == 1 else B / sigma_diag[:, None]
    Dinv_X = X / sigma_diag[:, None]
    small = np.eye(X.shape[1]) + X.T @ Dinv_X
    c = np.linalg.solve(small, X.T @ Dinv_B)
    return Dinv_B - Dinv_X @ c

def sherman_morrison(A_inv, u, v):
    Au = A_inv @ u
    vA = v @ A_inv
    denominator = 1 + v @ Au

    if np.isclose(denominator, 0):
        raise ValueError
    return A_inv - np.outer(Au, vA) / denominator

def logdet_rank_one_update(logdet_A, A_inv, u, v):
    u = np.asarray(u).reshape(-1)
    v = np.asarray(v).reshape(-1)

    delta = v @ A_inv @ u

    if delta <= -1:
        raise ValueError

    return logdet_A + np.log1p(delta)
