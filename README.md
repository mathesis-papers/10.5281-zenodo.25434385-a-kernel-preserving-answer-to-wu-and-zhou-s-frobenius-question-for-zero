# A kernel-preserving answer to Wu and Zhou's Frobenius question for zero Cholesky fibers

**Authors:** Haobo Ma, Wenlin Zhang

We answer open problem (iv) of Wu and Zhou (arXiv:2609.00533v1, §8, p. 43) by pairing independent columns in their bordering construction to obtain a Frobenius-equivariant, rank-preserving bijection over every finite field of characteristic two without ordering field elements. The map takes upper triangular square-zero matrices to upper triangular zero Cholesky roots with exactly the same kernel. It commutes with field embeddings in characteristic two and with leading principal truncation. We count both families for each prescribed kernel.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25434386](https://doi.org/10.5281/zenodo.25434386)
- Concept DOI: [https://doi.org/10.5281/zenodo.25434385](https://doi.org/10.5281/zenodo.25434385)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [wu-zhou-cholesky](https://mathesis-omega-research.apps.chrono-ai.fun/papers/wu-zhou-cholesky?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). A kernel-preserving answer to Wu and Zhou's Frobenius question for zero Cholesky fibers. Mathesis, version 1. https://doi.org/10.5281/zenodo.25434386

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0b8e5c633c617d660d0e7b09e12780539b717ab0/D5/S3/QuadraticForms/FrobeniusCholeskyResult.lean#L577) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0b8e5c633c617d660d0e7b09e12780539b717ab0/D5/S3/QuadraticForms/FrobeniusCholeskyResult.lean#L577) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0b8e5c633c617d660d0e7b09e12780539b717ab0/D5/S3/QuadraticForms/FrobeniusCholeskyResult.lean#L577) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0b8e5c633c617d660d0e7b09e12780539b717ab0/D5/S3/QuadraticForms/FrobeniusCholeskyResult.lean#L577) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
