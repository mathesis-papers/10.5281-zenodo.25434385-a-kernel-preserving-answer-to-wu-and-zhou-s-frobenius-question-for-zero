# A kernel-preserving answer to Wu and Zhou's Frobenius question for zero Cholesky fibers

Build the note with Tectonic 0.17.0: `tectonic note.tex`. Alternatively,
run `pdflatex -interaction=nonstopmode -halt-on-error note.tex` twice
with Latin Modern, AMS, `geometry`, `booktabs`, `array`, `hyperref` and `xurl`
installed. References are included in the main source.

Run `python3 verify.py` (Python 3.10 or newer, standard library only) to
reproduce `checks.txt`. The checker enumerates all upper triangular matrices
of sizes 0–5 over F₂ and 0–3 over F₄ and F₈, and compares the two fibers
using the defining matrix equations. It checks ranks by row elimination,
full kernels by testing each vector, the product formula for each observed
kernel by counting its matrices,
both bijection directions by injectivity and set equality, compatibility
with Frobenius and all leading principal truncations, and the inclusions
of F₂ in F₄ and F₈ within those ranges. The field models use the binary
polynomials x+1, x²+x+1 and x³+x+1, respectively.

`FrobeniusCholeskyResult.result` proves bijectivity, preservation of rank,
and Frobenius equivariance for characteristic-two fields of cardinality 2ᵉ
(e ≥ 1); `uniform_rank_recipe` supplies the characteristic-two-field-uniform
bijection and rank result. The written proof covers the compatibility with
embeddings and truncation, equality of kernels and the counting results.
The computations concern the standard Gram form.
The [Lean source](https://github.com/the-omega-institute/trureturing/blob/0b8e5c633c617d660d0e7b09e12780539b717ab0/D5/S3/QuadraticForms/FrobeniusCholeskyResult.lean#L577)
gives the exact declarations. The [recipe lemma](https://github.com/the-omega-institute/trureturing/blob/0b8e5c633c617d660d0e7b09e12780539b717ab0/D5/S3/QuadraticForms/FrobeniusCholeskyRecipes.lean#L119) gives compatibility of arithmetic expressions with embeddings.

Copyright 2026 Haobo Ma and Wenlin Zhang. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
