# Interface cost of a dark diffraction disk

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers, 50% each including direction and computing resources.

At area fraction 2/(π√3), can a periodic two-phase film have a ratio of first occupied wavenumber to interface per area strictly above π? Read the [18-page note](proof.pdf) or [Markdown source](proof.md). The proposed results are for review.

* §§1–4: scaling, connection to equal-diffusivity transport, layers and triangular disks, and the obstruction if the first reciprocal shell is occupied.
* §§5–6: universal bound using a signed radial average, sharp at half filling.
* §§7–12: quantitative local bound for perturbed disks at the specified fill in any fixed supercell, retaining the original gap. This does not treat a reduced gap traded for lower perimeter.
* §§13–17: conversion of any strict violation into a finite system of strict tests, with no size estimate. The proof uses a fixed point to correct all the required moments exactly.

## Running the checks

Tested with Python 3.12.3. Enable assertions. The checker and controls use only python-flint beyond the standard library. For all checks:

```sh
python3 -m pip install python-flint==0.9.0 numpy==2.5.5 scipy==1.18.1 sympy==1.14.0
python3 bounds.py
python3 controls.py
python3 verify.py calibration.json 420
```

The last command **should exit 1** with “No strict violation certified.” The [two-strip example](calibration.json) has one pair of low reciprocal vectors. Its corrected geometry has K/s at least 3.14149; the lower bound falls short of π. [Controls](controls.py) includes nine rejection cases, compares 120 boundary integrals to products of one-dimensional integrals and enumerates the modes of an oblique test cell independently.

[Bounds](bounds.py) checks the kernel, calibration, polynomial estimates and final rational constants, and samples 7,378 frequency positions in a reference triangle as a separate diagnostic. The grid and floating quadrature are not used as proofs.

## Submitting a witness

Run [the checker](verify.py) on a JSON file with the following keys. Use integers or rational strings such as "1/3" for every scalar, no floating point numbers.

- **columns**: two physical basis vectors in positive orientation. All following spatial coordinates are fractional, in the unit square.
- **cutoff**: positive strict lower cutoff for nonforward diffraction, in angular wavenumbers, off the reciprocal shells.
- **triangles**: a list of counterclockwise triangles given by three points each, with disjoint interiors. Use matching edges including across the periodic seam for the tightest bound.
- **radius**: common reserve radius for corrections in fractional coordinates.
- **patches**: triples [x,y,t] giving centers and trial fractional areas. Use separated disks clear of every surviving edge and strictly inside the square. The checker infers addition or removal from the phase there. Provide a spanning frame with enough slack as in §13.
- **slack**: the positive moment allowance δ in (8).

The optional second argument sets the precision in bits (minimum and default 256). The only positive outcome is “strict counterexample certified” with exit status zero. An assertion, enclosure too wide for a strict test, arithmetic exception or resource failure is not a decision. The checker bounds a corrected pattern's ratio, not the ratio of the raw triangles. See §§13–14 for the inequalities and §§15–17 for why rational data suffice, allowing unbounded precision and resources in principle. The general inequality remains a mathematical question.

## Reproduction and record

Rebuild with Pandoc and TeX Live and the included [header](layout.tex):

```sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
```

[Development](development.jsonl) contains 56 selected, redacted records of work with OpenAI Codex (gpt-6.3-astra xhigh): research checks, program drafts and edits, public progress messages and manuscript sections. [Output excerpts](trace.jsonl) are a subset. The records are neither a full transcript nor executable; use the finished scripts and note.

Text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Referenced works retain their own terms.
