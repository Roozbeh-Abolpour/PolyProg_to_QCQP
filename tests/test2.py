from polyprog_to_qcqp.monomial.monomial import Monomial
from polyprog_to_qcqp.factorization_tree.factorization_tree import *


M={Monomial([1,0]),Monomial([0,2]),Monomial([0,0]), Monomial([1,1]), Monomial([2,0]),Monomial([0,4])}



V,E=optimal_tree(M,set(),set(),0)
print("Optimal tree:")
print("Vertices:")      
for m in V:    
    print(m)        
print("Edges:")
for m1,m2 in E:
    print(f"{m1}---{m2} ")

