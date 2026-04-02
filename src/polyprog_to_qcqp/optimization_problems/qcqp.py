import numpy as np

class QCQP:
    def __init__(self, Q0,q0,c0,Qs,qs,cs,Qes,qes,ces,A,b,Ae,be):        
        self.objective_Q=np.array(Q0, dtype=float)
        self.objective_q=np.array(q0, dtype=float).reshape(-1)
        self.objective_c=float(c0)
        self.quadratic_ineq_Q=[np.array(Q, dtype=float) for Q in Qs]
        self.quadratic_ineq_q=[np.array(q, dtype=float).reshape(-1) for q in qs]
        self.quadratic_ineq_c=[float(c) for c in cs]
        self.quadratic_eq_Q=[np.array(Q, dtype=float) for Q in Qes]
        self.quadratic_eq_q=[np.array(q, dtype=float).reshape(-1) for q in qes]
        self.quadratic_eq_c=[float(c) for c in ces]        
        self.linear_ineq_A=np.array(A, dtype=float)
        self.linear_ineq_b=np.array(b, dtype=float).reshape(-1)
        self.linear_eq_A=np.array(Ae, dtype=float)
        self.linear_eq_b=np.array(be, dtype=float).reshape(-1)
        self.n=self.objective_q.shape[0]

    def mat_to_str(self,A):
        A=np.array(A)
        str="["
        if A.ndim==1:
            for i in range(A.shape[0]):
                str+=f"{A[i]:.2f},"
            str=str[:-1]
            str+="]"
            return str
        for i in range(A.shape[0]):
            for j in range(A.shape[1]):
                str+=f"{A[i][j]:.2f},"
            str=str[:-1]
            str+=";\n"
        str=str[:-2]   
        str+="]"
        return str
    
    def __str__(self):
        str="Minimize\n"
        str+=f"x'*{self.mat_to_str(self.objective_Q)}*x + {self.mat_to_str(self.objective_q)}'*x + {self.objective_c}\n"
        str+="Subject to:\n"
        for i in range(len(self.quadratic_ineq_Q)):
            str+=f"x'*{self.mat_to_str(self.quadratic_ineq_Q[i])}*x + {self.mat_to_str(self.quadratic_ineq_q[i])}'*x + {self.quadratic_ineq_c[i]} <= 0\n"
        for i in range(len(self.quadratic_eq_Q)):
            str+=f"x'*{self.mat_to_str(self.quadratic_eq_Q[i])}*x + {self.mat_to_str(self.quadratic_eq_q[i])}'*x + {self.quadratic_eq_c[i]} == 0\n"
        for i in range(len(self.linear_ineq_A)):
            str+=f"{self.mat_to_str(self.linear_ineq_A[i, :])}*x <= {self.linear_ineq_b[i]}\n"
        for i in range(len(self.linear_eq_A)):
            str+=f"{self.mat_to_str(self.linear_eq_A[i, :])}*x == {self.linear_eq_b[i]}\n"
        return str