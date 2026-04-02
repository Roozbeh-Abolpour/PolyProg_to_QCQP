# PolyProg_to_QCQP

## Overview

**PolyProg_to_QCQP** is a Python package for converting polynomial optimization problems into equivalent **Quadratically Constrained Quadratic Programs (QCQPs)**.

The core idea is to construct a **lifted representation** of polynomial expressions using an optimal set of auxiliary variables, such that the resulting QCQP is **exact and compact**.

This framework is particularly useful for:

* Polynomial optimization
* Nonconvex reformulations
* Control and energy system models
* Structured QCQP construction for advanced solvers

---

## Key Idea

Given a polynomial optimization problem, the method proceeds in two main steps:

### 1. Optimal Factorization Tree

Each monomial is decomposed into a sequence of quadratic products.
An **optimal factorization tree** is constructed to minimize the number of lifted variables.

* Nodes → monomials
* Edges → quadratic factorizations
* Objective → minimal lifting dimension

---

### 2. QCQP Construction

The final QCQP is built in two layers:

#### (a) Direct Reformulation

* Polynomial objective → quadratic objective
* Polynomial inequalities → quadratic constraints
* Polynomial equalities → quadratic constraints

#### (b) Consistency Constraints

For each factorization:
[
z = z_1 \cdot z_2
]
a quadratic equality is added to enforce correctness.

---

## Installation

Clone the repository and install in editable mode:

```bash
git clone https://github.com/Roozbeh-Abolpour/PolyProg_to_QCQP.git
cd PolyProg_to_QCQP
pip install -e .
```

---

## Usage

### Simple Example

```python
from polyprog_to_qcqp.monomial.monomial import Monomial
from polyprog_to_qcqp.mvpoly.mvpoly import MVPoly

# Define variables
x1 = Monomial([1,0])
x2 = Monomial([0,1])

# Build polynomial: x1^2 + x1*x2
p = MVPoly.from_dict({
    x1 * x1: 1,
    x1 * x2: 1
})

# Convert to QCQP (example workflow)
# qcqp = convert_to_qcqp(p)
```

---

## Example Script

Run the large example:

```bash
python examples/polyop_to_qcqp_large.py
```

This generates:

* lifted variables
* factorization structure
* final QCQP matrices

---

## Project Structure

```
PolyProg_to_QCQP/
├─ src/polyprog_to_qcqp/
│  ├─ monomial/              # Monomial representation
│  ├─ mvpoly/                # Multivariate polynomial class
│  ├─ quadratization/        # Basis selection and lifting
│  ├─ factorization_tree/    # Optimal factorization logic
│  ├─ convertor/             # QCQP construction
│  └─ optimization_problems/ # Problem definitions
├─ tests/                    # Test scripts
├─ examples/                 # Usage examples
├─ docs/                     # Supporting documents
├─ pyproject.toml
└─ README.md
```

---

## Notes

* The framework focuses on **exact reformulation**, not approximation.
* Output QCQPs may still be **nonconvex**, depending on the original problem.
* Current tests are script-based; future versions may include full unit testing.

---

## Limitations

* No parallelization currently implemented
* Some operations depend on set ordering (may affect reproducibility)
* API is still evolving

---

## License

This project is licensed under the MIT License.
