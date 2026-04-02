import numpy as np
from polyprog_to_qcqp.optimization_problems.qcqp import QCQP
from polyprog_to_qcqp.factorization_tree.factorization_tree import *

def extract_monomials(poly_op):
    monomials=set()
    if poly_op.objective_mvp:
        monomials.update(poly_op.objective_mvp.monomials)
    for mvp in poly_op.eq_mvps:
        monomials.update(mvp.monomials)
    for mvp in poly_op.ineq_mvps:
        monomials.update(mvp.monomials)
    return monomials


def convert_poly_op_to_qcqp(poly_op):       
    n=poly_op.n
    M= extract_monomials(poly_op)
    V,E=optimal_tree(M,set(),set(),0)
    
    idxV={m: i for i,m in enumerate(V)}
    m0=Monomial([0]*n)
    prod_dict={}
    for e in E:
        m1=e[0]
        m2=e[1]
        prod_dict[m1*m2]=(idxV[m1],idxV[m2])
    
    Q0=np.zeros((len(V),len(V)))
    q0=np.zeros((len(V),1))
    c0=poly_op.objective_mvp.coefficient(m0)
    for m in poly_op.objective_mvp.monomials:
        if m==m0:
            continue
        if m in V:
            idx=idxV[m]
            q0[idx]=poly_op.objective_mvp.coefficient(m)
        else:
            t=prod_dict[m]
            idx1=t[0]       
            idx2=t[1]
            Q0[idx1][idx2]+=0.5*poly_op.objective_mvp.coefficient(m)
            Q0[idx2][idx1]+=0.5*poly_op.objective_mvp.coefficient(m)
    
    Qs=[]
    qs=[]
    cs=[]   
    A=[]
    b=[]
    for mvp in poly_op.ineq_mvps:
        if mvp.degree<2:
            a=[0]*len(V)            
            for m in mvp.monomials:                
                if m in V:
                    idx=idxV[m]
                    a[idx]=mvp.coefficient(m)                
            A.append(a)
            b.append(-mvp.coefficient(m0))
            continue        
        Q=np.zeros((len(V),len(V)))
        q=np.zeros((len(V),1))
        c=mvp.coefficient(m0)
        for m in mvp.monomials:
            if m==m0:
                continue
            if m in V:
                idx=idxV[m]
                q[idx]=mvp.coefficient(m)
            else:
                t=prod_dict[m]
                idx1=t[0]       
                idx2=t[1]
                Q[idx1][idx2]+=0.5*mvp.coefficient(m)
                Q[idx2][idx1]+=0.5*mvp.coefficient(m)
        Qs.append(Q)
        qs.append(q)
        cs.append(c)
    
    Qes=[]
    qes=[]  
    ces=[]
    Ae=[]
    be=[]   
    for mvp in poly_op.eq_mvps:
        if mvp.degree<2:
            a=[0]*len(V)            
            for m in mvp.monomials:
                if m==m0:
                    continue
                if m in V:
                    idx=idxV[m]
                    a[idx]=mvp.coefficient(m)                
            Ae.append(a)
            be.append(-mvp.coefficient(m0))
            continue        
        Q=np.zeros((len(V),len(V)))
        q=np.zeros((len(V),1))
        c=mvp.coefficient(m0)
        for m in mvp.monomials:
            if m==m0:
                continue
            if m in V:
                idx=idxV[m]
                q[idx]=mvp.coefficient(m)
            else:
                t=prod_dict[m]
                idx1=t[0]       
                idx2=t[1]
                Q[idx1][idx2]+=0.5*mvp.coefficient(m)
                Q[idx2][idx1]+=0.5*mvp.coefficient(m)
        Qes.append(Q)
        qes.append(q)
        ces.append(c)
    
    for m in prod_dict:  
        if m not in V:
            continue
        idx=idxV[m]          
        idx1=prod_dict[m][0]
        idx2=prod_dict[m][1]
        Q=np.zeros((len(V),len(V)))
        q=np.zeros((len(V),1))
        c=0
        Q[idx1][idx2]=0.5
        Q[idx2][idx1]=0.5
        q[idx]=-1
        Qes.append(Q)    
        qes.append(q)
        ces.append(c)
    return QCQP(Q0,q0,c0,Qs,qs,cs,Qes,qes,ces,A,b,Ae,be)