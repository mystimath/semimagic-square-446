# A primitive 3×3 semimagic square of distinct squares with seven equal line sums

**Mustapha Rherrad**  
Independent Researcher, [Mystimath](https://mystimath.org)  
ORCID: [0009-0003-5681-6412](https://orcid.org/0009-0003-5681-6412)  
DOI: [10.5281/zenodo.21375945](https://doi.org/10.5281/zenodo.21375945)

**Version 1.0.1 — 15 July 2026**

## Abstract

We report the independent rediscovery and formal verification of a primitive
3×3 semimagic square whose nine entries are distinct positive integer squares
and for which seven of the eight standard line sums are equal. The same class
was posted earlier under the display name “Navin Kumar shah” in a 20 September 2023 online comment,
with one evident typographical error [5]. The common sum is itself a square,
`257049 = 507²`.
An exhaustive computation over roots from 1 through 500 produced 3,661
canonical semimagic classes, including 3,054 primitive classes. Testing the six
transversals of every class found four classes with seven equal line sums: the
known Sallows class, its scalings by 2 and 3, and one distinct primitive class
with maximum root 446. The complete catalogue and an independent verifier are
provided. The enumeration engine is not distributed; consequently, the
published package audits every reported class and the transversal analysis but
does not independently reproduce the enumeration from first principles.

## 1. Introduction

A 3×3 magic square of distinct integer squares, with all three row sums, all
three column sums, and both diagonal sums equal, remains a well-known open
problem. A closely related target is a *near-magic squared square*: nine
distinct square entries for which seven of these eight standard line sums are
equal. Robertson [1] discussed equivalent formulations of the full problem.
Sallows [2] published a celebrated near-magic example in 1997, and Bremner [3]
subsequently studied squared squares with seven equal sums and constructed
parametric families.

The present computation independently recovers and classifies 3×3 semimagic
squares of distinct positive squares with roots bounded by 500, modulo the
natural row, column, and transpose symmetries. It recovers the Sallows class and
reveals a second primitive class admitting a magic transversal. This class has
maximum root 446 and common sum `507²`. An equivalent arrangement had
previously been posted under the display name “Navin Kumar shah” in a 2023 comment on *Plus Magazine*
[5].

## 2. Definitions

Let `R` be a positive integer. A square in the present search is a matrix

```text
x₁²  x₂²  x₃²
x₄²  x₅²  x₆²
x₇²  x₈²  x₉²
```

where the roots `x₁,…,x₉` are pairwise distinct integers in `{1,…,R}`.
It is *semimagic* when its three row sums and three column sums have a common
value `S`. It is *fully magic* when both main diagonals also sum to `S`.

A *transversal* selects one cell from each row and one cell from each column.
A 3×3 square has six transversals, corresponding to the six permutations of
three columns. A transversal can be moved onto a main diagonal by a row or
column permutation. Thus a semimagic class has a representative with one magic
diagonal exactly when at least one of its six transversals sums to `S`.

Two squares are considered equivalent when one can be obtained from the other
by permuting rows, permuting columns, and optionally transposing. A canonical
representative is retained for each orbit under this action. A class is called
*primitive* when the greatest common divisor of its nine roots is 1. Scaling
all roots by `k` multiplies every square entry and the common sum by `k²` and
therefore produces a non-primitive class when `k > 1`.

## 3. The max-root 446 class

A representative in which the magic transversal is the principal diagonal is

```text
 233²   446²    62²
 334²   218²   313²
 302²   103²   394²
```

or, in square values,

```text
 54289  198916    3844
111556   47524   97969
 91204   10609  155236
```

Every row and every column sums to

```text
S = 257049 = 507².
```

The principal diagonal also has this sum:

```text
233² + 218² + 394²
= 54289 + 47524 + 155236
= 257049.
```

The other diagonal is not magic:

```text
62² + 218² + 302² = 3844 + 47524 + 91204 = 142572.
```

Hence seven, but not eight, of the standard line sums are equal. The nine roots
have greatest common divisor 1, so the class is primitive. Its canonical form
in the accompanying catalogue is

```text
 62  233  446
313  334  218
394  302  103
```

and the displayed near-magic form is obtained by reordering its columns as
`(2,3,1)`.

## 4. Exhaustive computation through R = 500

The completed computation used positive roots from 1 through 500 and required
all nine roots to be distinct. It enumerated all unordered triples of roots,
grouped them by their exact sums of squares, combined disjoint triples as the
first two rows, and deduced the third row from the required column sums.
Candidates were retained only when all three deduced entries were positive
squares in range, all nine roots were distinct, and the third row belonged to
the indexed triple set. Valid candidates were reduced to canonical orbit
representatives under row permutations, column permutations, and transposition.

The enumeration was divided into 256 shards and completed on 15 July 2026. The
number of indexed triples was independently checked against
`C(500,3) = 20,708,500`. All shards and record formats were validated after the
run. The principal aggregate statistics were:

| Quantity | Value |
|---|---:|
| Completed shards | 256 / 256 |
| Indexed triples | 20,708,500 |
| Distinct sums of three squares | 553,403 |
| Sum groups containing at least three triples | 498,338 |
| Maximum group size | 261 |
| Pairs of triples tested | 717,849,658 |
| Disjoint pairs | 682,753,714 |
| Alignments tested | 4,096,522,284 |
| Deduced third rows consisting of squares | 22,744 |
| Deduced rows found in the triple index | 7,322 |
| Canonical solution classes | 3,661 |
| Primitive classes | 3,054 |
| Search time | 3,776.288869 s |
| Total invocation time | 3,786.13 s |

The on-disk record set contained exactly 248,502,000 bytes. A separate format
validation confirmed all 20,708,500 records and all 256 shards. Twenty-two unit
tests passed following the run. These figures are preserved in the accompanying
JSON summary.

## 5. Transversal analysis

For every one of the 3,661 canonical classes, all six transversals were tested.
Exactly four classes contain a transversal whose sum equals the semimagic
constant:

| Maximum root | Common sum | Root gcd | Canonical root rows | Magic-transversal roots |
|---:|---:|---:|---|---|
| 127 | 21,609 = 147² | 1 | `2,74,127 / 94,97,58 / 113,82,46` | `74,58,113` |
| 254 | 86,436 = 294² | 2 | `4,148,254 / 188,194,116 / 226,164,92` | `148,116,226` |
| 381 | 194,481 = 441² | 3 | `6,222,381 / 282,291,174 / 339,246,138` | `222,174,339` |
| 446 | 257,049 = 507² | 1 | `62,233,446 / 313,334,218 / 394,302,103` | `233,218,394` |

The first class is the Sallows class. The classes with maximum roots 254 and
381 are precisely its scalings by 2 and 3. The maximum-root 446 class has root
gcd 1 and belongs to a different canonical orbit; it is therefore primitive
and distinct from Sallows. Each of the four classes has exactly one magic
transversal among the six. No class in the catalogue has a fully magic
representative.

Within the stated search domain, the 446 class is consequently the only
primitive magic-transversal class other than Sallows.

## 6. Prior art and attribution

Sallows's 1997 article [2] gives the primitive maximum-root 127 example with
common sum `147²`. Bremner [3] explicitly identifies it as a squared square
with seven of eight sums equal and develops parametric families of related
objects. The problem and its arithmetic context also appear in Robertson [1]
and later surveys of magic squares of squares. OEIS A265198 [4], created by
Arkadiusz Wesołowski, records initial magic sums of 3×3 semimagic squares made
from nine distinct nonnegative squares.

A prior-art search was conducted in July 2026 using the exact common sum
`257049`, the nine roots, multiple subsets of the square entries, the maximum
root 446, and combinations of the terms “semimagic square”, “magic square of
squares”, “squared square”, and “seven equal sums”. The consulted indexed
literature, OEIS material, specialist web pages, and general web results did not
initially produce this exact class or an equivalent arrangement. After the
release of version 1.0.0, an earlier occurrence was brought to the author's
attention in a comment posted under the display name “Navin Kumar shah” on 20 September 2023 beneath
the *Plus Magazine* article “Win money with magic squares” [5]. Shah gives the
roots in the arrangement

```text
218  313  314
103  394  302
446   62  233
```

and states the common sum `257049` and the exceptional diagonal sum `465708`.
The printed `314` is evidently a typographical error for `334`: replacing it
by `334` makes all six row and column sums equal to `257049`, while
`334² + 394² + 446² = 465708`, exactly the diagonal total stated in the
comment. After this correction, the arrangement contains the same nine roots
and is equivalent under the symmetries used here to the maximum-root 446 class
in Section 3. Figure 1 preserves the relevant public page as viewed on 15 July
2026. The display name is reported exactly as shown; the comment does not
establish the poster's verified identity.

![**Figure 1.** Screenshot of the public *Plus Magazine* comment page, captured
15 July 2026. The 2023 max-root 446 square appears under the display name
“Navin Kumar shah”; the later 2025 squares appear separately under the display
name “Navin451.” No identity link between those display names is
asserted.](figures/plus_comment_12278_2026-07-15.png){ width=95% }

The same page contains three further squares posted under the display name
“Navin451” on 8 November 2025. Direct calculation confirms that each uses nine
distinct positive square entries and has exactly seven equal standard line
sums. Their common sums are respectively `46010409`, `52814646`, and
`48783606`; their unequal diagonal sums are respectively `18125292`,
`26444883`, and `26444883`. The page supplies no evidence that “Navin451” and
“Navin Kumar shah” identify the same person.

Accordingly, this note makes no claim of priority for the numerical square.
Its contribution is the independent rediscovery and reproducible formal
verification of the class, together with its placement in the exhaustive
classification through `R = 500` reported here.

## 7. Published data and independent verification

The reproducibility package contains:

- `data/semimagic_squares_R500_catalog.csv`: all 3,661 canonical classes;
- `data/magic_transversal_classes_R500.csv`: the four classes listed above;
- `data/search_summary_R500.json`: the completed-run statistics and results;
- `src/verify_catalog.py`: an independent verifier;
- `SHA256SUMS`: cryptographic hashes of the distributed files.

The verifier uses only the Python standard library. For every catalogue row it
checks positivity and range, pairwise root distinctness, the root-to-square
mapping, all six row and column sums, the stored maximum root, the root gcd,
the primitive flag, and duplicate canonical representatives. It then evaluates
all six transversals independently and confirms the exact four-class result.
Run it from the package root with:

```console
python src/verify_catalog.py
```

Expected final lines include:

```text
OK: 3,661 canonical classes
OK: 3,054 primitive classes
OK: 4 magic-transversal classes (max roots 127, 254, 381, 446)
OK: max-root 446 class is primitive and has magic sum 257,049 = 507^2
```

## 8. Reproducibility limits

The enumeration engine is intentionally not distributed because it remains in
active development for searches at larger bounds. The public verifier does not
generate the 3,661 classes and therefore cannot, by itself, prove that no class
was omitted by the private enumeration. It does provide complete independent
verification of every published class, the reported primitive count, and the
transversal classification of the published catalogue.

Accordingly, two levels of claim should be distinguished:

1. The algebraic validity, primitivity, and near-magic property of the 446 class
   are directly and independently reproducible from the published files.
2. Exhaustiveness through `R = 500` rests on the documented complete run,
   shard and record validation, internal tests, and the frozen output catalogue.

This limitation is stated to prevent the archival package from implying a
stronger form of reproducibility than it supplies.

## 9. Conclusion

The exhaustive `R = 500` catalogue contains 3,661 canonical semimagic classes
of nine distinct positive squares, of which 3,054 are primitive. Only four
classes admit a magic transversal. Three are Sallows and its scalings by 2 and
3. The fourth has maximum root 446, is primitive, has common sum `507²`, and is
distinct from the Sallows orbit. It was independently rediscovered by the
present computation; an equivalent arrangement had already been posted by
the display name “Navin Kumar shah” in 2023 [5]. The exhaustive classification and verification
through `R = 500` remain the principal contributions of this work. Searches at
higher root bounds will explicitly compare any recovered classes with the three
verified 2025 squares posted under the display name “Navin451” and will report
any match.

## References

1. J. P. Robertson, “Magic Squares of Squares,” *Mathematics Magazine* 69(4)
   (1996), 289–293. DOI:
   [10.1080/0025570X.1996.11996457](https://doi.org/10.1080/0025570X.1996.11996457).
2. L. Sallows, “The Lost Theorem,” *The Mathematical Intelligencer* 19(4)
   (1997), 51–54. [Author-hosted PDF](https://www.leesallows.com/files/The_Lost_Theorem.pdf).
3. A. Bremner, “On squares of squares,” *Acta Arithmetica* 88(3) (1999),
   289–297. DOI:
   [10.4064/aa-88-3-289-297](https://doi.org/10.4064/aa-88-3-289-297).
4. A. Wesołowski, “Magic sums of 3 X 3 semimagic squares composed of squares,”
   *The On-Line Encyclopedia of Integer Sequences*, A265198 (2015),
   [https://oeis.org/A265198](https://oeis.org/A265198).
5. “Navin Kumar shah” (display name), comment on “Win money with magic squares,” *Plus Magazine*,
   20 September 2023,
   [https://plus.maths.org/comment/12278](https://plus.maths.org/comment/12278).

## License

Copyright © 2026 Mustapha Rherrad.

This note and the accompanying data are licensed under the Creative Commons
Attribution 4.0 International License (CC BY 4.0). The verification source code
is licensed separately under the MIT License.
