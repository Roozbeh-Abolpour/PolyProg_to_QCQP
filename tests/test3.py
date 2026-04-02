from polyprog_to_qcqp.convertor.convertor import *
from polyprog_to_qcqp.monomial.monomial import *
from polyprog_to_qcqp.mvpoly.mvpoly import *
from polyprog_to_qcqp.optimization_problems.qcqp import QCQP
from polyprog_to_qcqp.optimization_problems.poly_op import PolyOp

from polyprog_to_qcqp.convertor.convertor import *
from polyprog_to_qcqp.monomial.monomial import *
from polyprog_to_qcqp.mvpoly.mvpoly import *
from polyprog_to_qcqp.optimization_problems.poly_op import PolyOp

P0 = MVPoly(
    [
        Monomial([3,0,0]),
        Monomial([1,1,1]),
        Monomial([0,2,1]),
        Monomial([1,0,0]),
        Monomial([0,0,0])
    ],
    [2,-1,3,4,-5]
)

P1 = MVPoly(
    [
        Monomial([2,1,0]),
        Monomial([0,0,2]),
        Monomial([0,1,0]),
        Monomial([0,0,0])
    ],
    [1,-2,3,1]
)

P2 = MVPoly(
    [
        Monomial([1,2,0]),
        Monomial([0,1,1]),
        Monomial([1,0,0]),
        Monomial([0,0,0])
    ],
    [2,1,-4,6]
)

P3 = MVPoly(
    [
        Monomial([0,0,3]),
        Monomial([1,1,0]),
        Monomial([0,0,1]),
        Monomial([0,0,0])
    ],
    [1,-3,2,-7]
)

pop = PolyOp(P0, [P1], [P2, P3])

qcqp = convert_poly_op_to_qcqp(pop)

print(qcqp)
