# A primitive 3×3 semimagic square of distinct squares with seven equal line sums

This repository is the reproducibility package for a primitive 3×3 semimagic
square of nine distinct positive squares. Its three rows, three columns, and
one diagonal have common sum `257049 = 507²`.

Author: Mustapha Rherrad, Independent Researcher at [Mystimath](https://mystimath.org),
[ORCID 0009-0003-5681-6412](https://orcid.org/0009-0003-5681-6412).

Archived record: [10.5281/zenodo.21375945](https://doi.org/10.5281/zenodo.21375945).

Publication note: [PDF v1.0.0](note/semimagic_square_446_v1.0.0.pdf) and
[Markdown source](note/note.md).

```text
233²  446²   62²
334²  218²  313²
302²  103²  394²
```

The complete catalogue contains 3,661 canonical classes found for positive,
pairwise-distinct roots at most 500. Of these, 3,054 are primitive. Exactly
four classes admit a magic transversal: the Sallows class, its scalings by 2
and 3, and the max-root 446 class presented here.

## Historical context and apparent novelty

Lee Sallows published his well-known near-magic square of nine distinct squares
in 1997 in *The Mathematical Intelligencer*. It has seven equal line sums, a
common sum of `21609 = 147²`, and maximum root 127. The exhaustive `R = 500`
catalogue recovers that class as well as its non-primitive scalings by 2 and 3,
with maximum roots 254 and 381.

The max-root 446 class is not a scaling of the Sallows square: its nine roots
have greatest common divisor 1, and its canonical orbit is distinct under row
permutations, column permutations, and transposition. It is therefore a second
primitive class in this range with a magic transversal.

As of the prior-art search carried out in July 2026, no occurrence of this exact
class, its nine roots, or its common sum in this configuration was found in the
consulted literature, online catalogues, or indexed web pages. We therefore
report it as **apparently new**, not as a proven claim of absolute historical
priority. Relevant earlier work includes Lee Sallows, “The Lost Theorem” (1997),
and Andrew Bremner, “On squares of squares” (1999).

## Verification

Python 3.9 or newer is sufficient; no third-party package is required.

```console
python src/verify_catalog.py
```

The verifier checks every published representative and independently scans all
six transversals of every class. It verifies the catalogue but does not contain
or disclose the enumeration engine.

## Scope

The catalogue and verifier make the published solutions and transversal
classification auditable. The claim of exhaustive enumeration through
`R = 500` relies on the documented completed computation; generation from
scratch is intentionally outside this package.

## Licensing

The research note and catalogue data are licensed under CC BY 4.0; see
`LICENSE-DATA`. The independent Python verifier is licensed under the MIT
License; see `LICENSE-CODE`.

## Citation and status

This is a pre-publication package. Citation metadata, authorship, license, DOI,
and the final note will be completed before the first public release.
