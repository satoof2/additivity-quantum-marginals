# Additivity and Uniqueness in Discrete Tomography and the Quantum Marginal Problem

[Read the paper (PDF)](main.pdf) · [LaTeX source](main.tex) · [Exact example checks](verify.py)

When do a global spectrum and two marginal spectra determine a bipartite quantum state up to local changes of basis? This working paper treats data obtained from a rectangular table of nonnegative heights decreasing weakly along rows and columns. Its entries give the global spectrum, and its row and column sums give the two local spectra, all normalized by the same total.

## Main results

**Theorem 3, the quantum dichotomy.** The diagonal orbit is isolated exactly when it is the only orbit. This happens precisely when real row and column scores realize all strict comparisons between heights. Otherwise every neighborhood of the diagonal orbit contains an embedded closed disk centered there. The construction allows repeated and zero eigenvalues and real heights.

**Theorem 5, six equivalent conditions.** For a nonempty three-dimensional binary down-set the following conditions are equivalent.

- Strict separation of occupied and empty cells by coordinate scores.
- Unique reconstruction among arrays with entries in the unit interval.
- Unique binary reconstruction after every positive integer replication of the layers along a chosen axis.
- Every stretched Kronecker coefficient associated to the height table equals one.
- The sequence of these coefficients is bounded.
- The quantum solution space modulo local unitaries is a point.

The paper relates the classical criteria of Kemperman and Vallejo to Paradan's branching criterion. The direct construction of nearby quantum states is in [Sections 5–6](deformation.tex). The [appendix](invariants.tex) gives an alternative argument for the integral converse. The statements concern the specified class of spectral data. Section 9 explains why downward closure matters.

## A finite example

[Section 8](example.tex) revisits Vallejo's Example 3.12. A binary array with 60 occupied cells in a box of side five is uniquely determined by its labeled plane sums. At double scale the counts below hold for each choice of height axis.

| Object counted | Original | Doubled |
| --- | ---: | ---: |
| Binary arrays, with labeled copies | 1 | 33 |
| Distinct aggregate arrays after summing copies | 1 | 2 |
| Kronecker multiplicity | 1 | 2 |

The first two rows are checked by finite enumeration. The third follows from a separate representation-theoretic calculation in the paper.

## Reproduce

Build the manuscript with [Tectonic](https://tectonic-typesetting.github.io/) from the repository root. The verification script uses Python 3.10 or newer and its standard library.

~~~sh
tectonic main.tex
python3 verify.py | diff -u expected.txt -
~~~

The script checks the separating score signs, the rank on the eleven zero-score cells, the reconstruction counts, and the spectrum and both partial traces of an explicit second state in all three orientations. It uses exact arithmetic. The general theorems and all-scale multiplicity formula are mathematical arguments in the working paper.

## 日本語概要

三次元二値配列の平面和による復元と、二体量子状態のスペクトルによる一意性を、加法性を介して結び付ける英語の研究草稿です。非加法的な場合には標準状態の軌道の任意の近傍に閉円板が埋め込めることを示します。整数の高さを持つ場合には、実数での復元、全倍率での二値復元、Kronecker係数の伸長、量子的一意性を含む六条件を扱います。
