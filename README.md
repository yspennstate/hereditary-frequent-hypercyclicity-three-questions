# Upper density along a prescribed set, ergodic measures and mixing in hereditary frequent hypercyclicity

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25109065.svg)](https://doi.org/10.5281/zenodo.25109065)

Author: Yitzchak Shmalo, The Hebrew University of Jerusalem.

Archived on Zenodo: https://doi.org/10.5281/zenodo.25109065

Current version on Zenodo: https://doi.org/10.5281/zenodo.25158724

## Abstract

An operator is hereditarily frequently hypercyclic if, given countably many open sets and as many sets of times of positive lower density, one orbit visits each open set along a subset of positive lower density of the corresponding set of times; the upper version uses upper density. We answer three questions of Bayart, Grivaux, Matheron and Menet. For operators on separable Banach spaces, if some vector visits every open set along a subset of positive upper density of a fixed set of times, such vectors form a comeager set, so hereditary upper frequent hypercyclicity coincides with its weak form. An operator preserving an ergodic probability measure of full support is hereditarily upper frequently hypercyclic. There is a chaotic, topologically mixing, frequently hypercyclic operator on $\ell^1$ that is not hereditarily frequently hypercyclic, even in the weak sense.

## Files

- `hereditary-frequent-hypercyclicity-three-questions.tex`, `hereditary-frequent-hypercyclicity-three-questions.pdf`: the paper.
- `check_blocks.py`: exact finite checks of the block construction of Section 4 (orbit formula, periods, column norms, tail transfer bound) and of the lower-density bound for the set of times (Python 3, standard library only); output in `CHECK.log`.

The questions are from F. Bayart, S. Grivaux, É. Matheron and Q. Menet, *Hereditarily frequently hypercyclic operators and disjoint frequent hypercyclicity*, Ergodic Theory Dynam. Systems 45 (2025), 3021–3072, https://doi.org/10.1017/etds.2025.13, arXiv:2409.07103 (Questions 9.3, 9.7 and 9.23, and Remark 3.24).
