# Additivity and Uniqueness in Discrete Tomography and the Quantum Marginal Problem

[English PDF](main.pdf) · [日本語版 PDF](ja/main.pdf) · [English source](main.tex) · [日本語版 LaTeX](ja/main.tex) · [Exact example checks](verify.py)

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

[Section 8](example.tex) revisits Vallejo's Example 3.12. A binary array with 60 occupied cells in a box of side five is uniquely determined by its labeled plane sums. The fractional reconstructions form a segment. Each interior point lifts to a circle of inequivalent quantum states, while each endpoint lifts to a single orbit. The entire orbit space is a sphere for each choice of height axis. This classification uses the specific block structure of this example.

| Object counted | Original | Doubled | Tripled | Fourfold |
| --- | ---: | ---: | ---: | ---: |
| Binary arrays, with labeled copies | 1 | 33 | 487 | 10,849 |
| Distinct aggregate arrays after summing copies | 1 | 2 | 2 | 3 |
| Kronecker multiplicity | 1 | 2 | 2 | 3 |

The code enumerates the first row through scale four and the second through scale two. Section 8 derives all three rows for arbitrary scale. Equality of the last two rows here uses the special form of the example.

## Reproduce

Build the manuscript with [Tectonic](https://tectonic-typesetting.github.io/) from the repository root. The Japanese build uses xeCJK and the Harano Aji fonts. The verification script uses Python 3.10 or newer and its standard library.

~~~sh
tectonic main.tex
(cd ja && tectonic main.tex)
python3 verify.py | diff -u expected.txt -
~~~

The script checks the separating score signs, the rank on the eleven zero-score cells, the reconstruction counts, the rank-five transfer matrix, and the spectrum and both partial traces of an explicit second state in all three orientations. It uses exact arithmetic. The general theorems and all-scale multiplicity formula are mathematical arguments in the working paper.

## 日本語概要

三次元二値配列の平面和による復元と、二体量子状態のスペクトルによる一意性を、加法性を介して結び付ける研究草稿です。[日本語版](ja/main.pdf)は本文と付録の全訳です。非加法的な場合には標準状態の軌道の任意の近傍に閉円板が埋め込めることを示します。整数の高さを持つ場合には、実数での復元、全倍率での二値復元、Kronecker係数の伸長、量子的一意性を含む六条件を扱います。

第8節では、体積60の例で実数解が線分になり、量子解の局所ユニタリ商が球面になる理由を、行列と位相の計算から説明します。一般の非加法的な場合には局所的な円板の存在を示し、商全体の球面性はこの例に限って論じます。
