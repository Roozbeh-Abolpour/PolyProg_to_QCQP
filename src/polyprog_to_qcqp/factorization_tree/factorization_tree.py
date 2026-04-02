from polyprog_to_qcqp.monomial.monomial import Monomial
from polyprog_to_qcqp.quadratization.optimal_basis import *
from math import inf

def optimal_tree(M,V,E,k,memo=None):
    if memo is None:
        memo = {}
    if k>=len(M):        
        return V.copy(),E.copy()
    if k==0 and isinstance(M,set):
        M=list(M)        
        M=[m for m in M if m.degree>1]
    key = (frozenset(M[:k]), frozenset(V), frozenset(E))
    if key in memo:
        Vn,En = memo[key]
        return Vn.copy(), En.copy()
    
    m=M[k]
    ps=factor_pairs(m)
    d=inf
    Vbest=set()
    Ebest=set()
    for m1, m2 in ps:
        if m1.degree==0 or m2.degree==0 or m1.powers<m2.powers:
            continue
        Vt=V.copy()
        Et=E.copy()
        Mt=M.copy()
        Vt.add(m1)
        Vt.add(m2)
        Et.add((m1,m2))
        if m1.degree > 1 and m1 not in Mt[k+1:]:
            Mt.append(m1)
        if m2.degree > 1 and m2 not in Mt[k+1:]:
            Mt.append(m2)
        Vn,En=optimal_tree(Mt,Vt,Et,k+1,memo)
        if len(Vn)<d:
            d=len(Vn)
            Vbest=Vn
            Ebest=En        
    memo[key]=(Vbest.copy(),Ebest.copy())
    return Vbest,Ebest