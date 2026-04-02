from polyprog_to_qcqp.convertor.convertor import convert_poly_op_to_qcqp
from polyprog_to_qcqp.monomial.monomial import Monomial
from polyprog_to_qcqp.mvpoly.mvpoly import MVPoly
from polyprog_to_qcqp.optimization_problems.poly_op import PolyOp


def print_section(title: str) -> None:
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)


def count_rows(A) -> int:
    try:
        return int(A.shape[0])
    except Exception:
        return 0


# ============================================================
# Large polynomial optimization example
# ============================================================

P0 = MVPoly(
    [
        Monomial([4, 0, 0, 0]),
        Monomial([2, 1, 0, 0]),
        Monomial([1, 1, 1, 0]),
        Monomial([0, 3, 0, 0]),
        Monomial([0, 1, 2, 0]),
        Monomial([0, 0, 0, 2]),
        Monomial([1, 0, 0, 0]),
        Monomial([0, 1, 0, 0]),
        Monomial([0, 0, 1, 0]),
        Monomial([0, 0, 0, 1]),
        Monomial([0, 0, 0, 0]),
    ],
    [3, -2, 4, 1, -3, 2, 5, -1, 2, 3, -7]
)

P1 = MVPoly(
    [
        Monomial([2, 1, 0, 0]),
        Monomial([0, 0, 2, 0]),
        Monomial([1, 0, 0, 1]),
        Monomial([0, 1, 0, 0]),
        Monomial([0, 0, 0, 0]),
    ],
    [1, -2, 3, 4, 1]
)

P2 = MVPoly(
    [
        Monomial([1, 2, 0, 0]),
        Monomial([0, 1, 1, 1]),
        Monomial([2, 0, 0, 0]),
        Monomial([0, 0, 1, 0]),
        Monomial([0, 0, 0, 0]),
    ],
    [2, 1, -1, -3, 5]
)

P3 = MVPoly(
    [
        Monomial([0, 0, 3, 0]),
        Monomial([1, 1, 0, 1]),
        Monomial([0, 0, 1, 1]),
        Monomial([1, 0, 0, 0]),
        Monomial([0, 0, 0, 0]),
    ],
    [1, -4, 2, 3, -6]
)

P4 = MVPoly(
    [
        Monomial([3, 0, 1, 0]),
        Monomial([0, 2, 0, 1]),
        Monomial([1, 0, 1, 0]),
        Monomial([0, 0, 0, 1]),
        Monomial([0, 0, 0, 0]),
    ],
    [2, -1, 3, -2, 4]
)

P5 = MVPoly(
    [
        Monomial([1, 0, 2, 0]),
        Monomial([0, 1, 0, 2]),
        Monomial([1, 1, 0, 0]),
        Monomial([0, 0, 1, 0]),
        Monomial([0, 0, 0, 0]),
    ],
    [-3, 2, 1, 4, -5]
)

pop = PolyOp(P0, [P1, P2], [P3, P4, P5])
qcqp = convert_poly_op_to_qcqp(pop)


# ============================================================
# Professional presentation of results
# ============================================================

print_section("Polynomial Optimization Problem Summary")
print(f"Original number of variables           : {pop.n}")
print(f"Number of inequality polynomials       : {len(pop.ineq_mvps)}")
print(f"Number of equality polynomials         : {len(pop.eq_mvps)}")
print(f"Objective polynomial degree            : {pop.objective_mvp.degree}")

print_section("Converted QCQP Summary")
print(f"Lifted QCQP number of variables        : {qcqp.objective_Q.shape[0]}")
print(f"Quadratic inequality constraints       : {len(qcqp.quadratic_ineq_Q)}")
print(f"Quadratic equality constraints         : {len(qcqp.quadratic_eq_Q)}")
print(f"Linear inequality constraints          : {count_rows(qcqp.linear_ineq_A)}")
print(f"Linear equality constraints            : {count_rows(qcqp.linear_eq_A)}")

print_section("Interpretation")
print("The conversion introduces a lifted variable space and produces:")
print("- a quadratic objective")
print("- quadratic inequality constraints from nonlinear inequalities")
print("- quadratic equality constraints from nonlinear equalities")
print("- additional quadratic consistency constraints for auxiliary monomials")

print_section("Full QCQP Representation")
print(qcqp)