from polyprog_to_qcqp.monomial.monomial import Monomial
from polyprog_to_qcqp.quadratization.optimal_basis import *


monomials={Monomial([2,0]), Monomial([1,1]), Monomial([2,1]), Monomial([2,2]),Monomial([0,4])}



opt_basis=optimal_quadratic_basis(monomials,set(),0)
print("Optimal basis:")
for m in opt_basis:    
    print(m)

