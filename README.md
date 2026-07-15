# A primitive 3×3 semimagic square of distinct squares with seven equal line sums

This repository is the reproducibility package for a primitive 3×3 semimagic
square of nine distinct positive squares. Its three rows, three columns, and
one diagonal have common sum `257049 = 507²`.

Author: Mustapha Rherrad, Independent Researcher at [Mystimath](https://mystimath.org),
[ORCID 0009-0003-5681-6412](https://orcid.org/0009-0003-5681-6412).

Archived record: [10.5281/zenodo.21375945](https://doi.org/10.5281/zenodo.21375945).

Publication note: [PDF v1.0.1](note/semimagic_square_446_v1.0.1.pdf) and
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

## Historical context and attribution

Lee Sallows published his well-known near-magic square of nine distinct squares
in 1997 in *The Mathematical Intelligencer*. It has seven equal line sums, a
common sum of `21609 = 147²`, and maximum root 127. The exhaustive `R = 500`
catalogue recovers that class as well as its non-primitive scalings by 2 and 3,
with maximum roots 254 and 381.

The max-root 446 class is not a scaling of the Sallows square: its nine roots
have greatest common divisor 1, and its canonical orbit is distinct under row
permutations, column permutations, and transposition. It is therefore a second
primitive class in this range with a magic transversal.

The present computation independently rediscovered the max-root 446 class. An
equivalent arrangement had already been posted under the display name “Navin Kumar shah” on 20
September 2023 in a [comment on *Plus Magazine*](https://plus.maths.org/comment/12278).
The comment prints `314²` where `334²` is required; `334` makes the stated
common sum `257049` and exceptional diagonal sum `465708` both exact. This
package therefore makes no claim of priority for the numerical square. Its
contribution is the formal verification of the primitive class and its
placement in the exhaustive classification through `R = 500`.
The repository also preserves a
[screenshot of the public comment page](note/figures/plus_comment_12278_2026-07-15.png),
captured on 15 July 2026. Three later squares shown there under the distinct
display name “Navin451” have been checked: all three have nine distinct square
entries and exactly seven equal standard line sums. The page does not establish
that the two display names belong to the same person.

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

Version 1.0.1 corrects the prior-art statement in version 1.0.0 and credits
the 2023 online comment posted under the display name “Navin Kumar shah.” The archived DOI identifies the public
Zenodo record.
