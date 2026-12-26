# Contributing to SCALE

Write in English. State the observation channel, comparator, cost convention, horizon and acceptance event. Supply a proof or mark the claim as open. Include a boundary case and identify which assumptions it tests. Distinguish mathematical antecedents from claims of priority.

## Building the paper

From the repository root, enter **papers/MIAT** and run the following with a TeX distribution including latexmk, BibTeX, Latin Modern and microtype.

    mkdir -p build
    latexmk -pdf -halt-on-error -outdir=build -jobname=MIAT main.tex
    cp build/MIAT.pdf MIAT.pdf

The article includes the canonical sources in theory, proofs and papers/technical_notes. Use one shared theorem counter and a unique label per statement. Check references, the global proof register, page numbers and operator cross-references after rebuilding. Commit the PDF and sources together. Exclude build intermediates.

Run `python -B -m unittest discover -s tests` to check the finite operations. See [execution domains](specifications/EXECUTION.md). Historical scripts remain under experiments with their original assumptions.
