# Twenty-one images from four Plummer spheres in a single gravitational lens plane

Nataliya Polikarpova · [ORCID](https://orcid.org/0009-0001-4898-207X)

[Physics Commons PC-91287](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91287) · [Proposal 11499](https://github.com/OpenRSI-Foundation/physics-commons/issues/11499) · [Zhang and Cui's research note](https://github.com/DelicateNorman/four-plummer-images/blob/97d496a8311d031c8015af16e13b445cc83af145/proof.md)

**Yes.** Twelve outer images persist and the central critical point splits into nine simple images. The [article](Article.pdf) gives both an analytic construction and a rational example. Section 4 adapts the proposers' elimination argument to exclude additional images even without assuming regularity in advance.

## Reproduction

- Build the [LaTeX source](Article.tex) with `tectonic Article.tex`.
- Run `python3 -I check.py` in this directory. The standard library suffices. The exact test checks the 21 boxes in [images.json](images.json) for all sources within maximum-norm distance 10^(-21) of the stated source.
- Alternatively download the proposers' [verify.py](https://github.com/DelicateNorman/four-plummer-images/blob/97d496a8311d031c8015af16e13b445cc83af145/verify.py) at the linked revision and run `python3 -I verify.py images.json`.

Both tests give 6 minima, 5 maxima and 10 saddles. They use different derivative bounds. Completeness follows from the algebraic proof in the paper.

OpenAI Codex (GPT-6) assisted with research, construction, proof development, coding and writing.

## AI session record

The [timestamped Codex session excerpt](trace/session.jsonl) covers the search, construction of the rational example, proof development and checks. Events 40 and 42 show the results of the two verification programs. Event 74 records the final run of both. The [manifest](trace/manifest.json) lists omissions and redactions. Its source hash identifies the original session file prefix through the last event of the research turn.

[Physics Commons submission 13495](https://github.com/OpenRSI-Foundation/physics-commons/issues/13495)
