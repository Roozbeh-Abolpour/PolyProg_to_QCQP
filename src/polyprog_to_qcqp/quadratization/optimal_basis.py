from polyprog_to_qcqp.monomial.monomial import Monomial
from polyprog_to_qcqp.mvpoly.mvpoly import MVPoly
from math import inf



def factor_pairs(m):    
    if m.degree<2:
        return {(m, Monomial([0]*len(m.powers)))}
    m_sm=m.submonomials()        
    pairs=set()
    for me in m_sm:
        m1=me
        t2=tuple(m.powers[i]-m1.powers[i] for i in range(len(m.powers)))
        m2=Monomial(t2)
        if m1.powers<m2.powers:
            continue        
        pairs.add((m1,m2))
    return pairs


def optimal_quadratic_basis(M, B, k, memo=None):
    if memo is None:
        memo = {}

    if k == 0 and isinstance(M, set):
        M = list(M)

    if k >= len(M):
        return B.copy()

    key = (k, frozenset(B))
    if key in memo:
        return memo[key].copy()

    m = M[k]
    pairs = factor_pairs(m)

    best_basis = None
    best_size = inf

    for m1, m2 in pairs:
        new_B = B.copy()
        new_B.add(m1)
        new_B.add(m2)
        basis = optimal_quadratic_basis(M, new_B, k + 1, memo)

        if len(basis) < best_size:
            best_size = len(basis)
            best_basis = basis

    memo[key] = best_basis.copy()
    return best_basis

