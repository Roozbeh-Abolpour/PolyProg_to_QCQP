import numpy as np

class PolyOp:
    def __init__(self, mvp0, ineq_mvps=None, eq_mvps=None):
        self.objective_mvp = mvp0
        self.ineq_mvps = ineq_mvps if ineq_mvps else []   
        self.eq_mvps = eq_mvps if eq_mvps else [] 

        nc = mvp0.n if mvp0 else 0

        for mvp in self.ineq_mvps + self.eq_mvps:
            if mvp.n != nc:
                raise ValueError("All MVPolys must have the same number of variables")

        self.n = nc