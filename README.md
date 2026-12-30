# btw, research

**Find a question, run the smallest example and see where the answer fails.** This is an offline index of experiments, proofs and code. Each result links to a specific version of a project. You can read the evidence on GitHub or search a local copy with Python 3.11 or newer. No packages or account required.

## Try a question

You have totals for groups of counters. One report might be wrong. Does that leave a single possible allocation?

```sh
python3 -BS find.py "noisy subset sums"
python3 -BS find.py --id noisy-counter-rows
```

The first result should be `noisy-counter-rows`. In the example, **157 different allocations fit**, including the original. The second command gives the assumptions, a failure case, the pinned source and a command for checking that number.

**Where do I run the check?** This repository contains the index. To recompute 157, [download the pinned project](#check-a-result), extract it and run the displayed command from the Subset Lists directory. Other results may require a build first. Searching this index never executes a project.

The **ID** names a question (`noisy-counter-rows`). The **repo** names the project (`subset-lists`). Search with either name. For `--id` use the question ID.

In a result, **Assumes** tells you which inputs qualify. **Countercheck** shows how an appealing shortcut or a change of assumptions can break the answer.

When you change an example, write down each candidate and check it against every observation. For two counters, keep columns for `x`, `y`, their sum and the reports each row misses. For a shifted signal, keep the possible starting positions and what each predicts at the measured site. This separates a lucky observation from a guarantee that works for every input.

## Questions

A linked question opens the relevant part of the application guide. **First check** takes you to an example, measurement or argument for that answer. Each link stays on the revision we checked.

<!-- questions -->
| Question | Project | First check |
| --- | --- | --- |
| [Can I change an ONNX model’s weight encoding without changing its centered values?](https://github.com/btw-research/roundaudit/blob/71bc6a16968a4af53309c845c91e9c67053f4f76/APPLICATIONS.md#comparison-model) | [roundaudit](https://github.com/btw-research/roundaudit/tree/71bc6a16968a4af53309c845c91e9c67053f4f76) | [MODEL.md](https://github.com/btw-research/roundaudit/blob/71bc6a16968a4af53309c845c91e9c67053f4f76/docs/MODEL.md#make-a-control) |
| [Can I reuse the same periodic repeat when I raise the maximum ring length?](https://github.com/btw-research/cellrings/blob/7375fbebc08d579470fa2762fbdbc48d297c7b59/APPLICATIONS.md#set-the-length-cutoff) | [cellrings](https://github.com/btw-research/cellrings/tree/7375fbebc08d579470fa2762fbdbc48d297c7b59) | [supercell.md](https://github.com/btw-research/cellrings/blob/7375fbebc08d579470fa2762fbdbc48d297c7b59/docs/supercell.md) |
| [Can a three-byte test expose an INT8 inference difference between CPUs without sharing my model?](https://github.com/btw-research/roundaudit/blob/71bc6a16968a4af53309c845c91e9c67053f4f76/APPLICATIONS.md#cpu-migration) | [roundaudit](https://github.com/btw-research/roundaudit/tree/71bc6a16968a4af53309c845c91e9c67053f4f76) | [triplet.json](https://github.com/btw-research/roundaudit/blob/71bc6a16968a4af53309c845c91e9c67053f4f76/evidence/triplet.json) |
| Can cumulative histogram counters settle a latency goal when the exact threshold is missing? | [bucketbracket](https://github.com/btw-research/bucketbracket/tree/eab70b2d2fb813be5a76a24634663808652b90ca) | [ambiguous.jsonl](https://github.com/btw-research/bucketbracket/blob/eab70b2d2fb813be5a76a24634663808652b90ca/examples/ambiguous.jsonl) |
| [Can the number of surviving objects stay constant while a mask resize drops one label and adds another?](https://github.com/btw-research/maskstep/blob/51a0431a4127b49a1a8e4b72fc1fe65930d4387e/APPLICATIONS.md#compare-resize-rules) | [maskstep](https://github.com/btw-research/maskstep/tree/51a0431a4127b49a1a8e4b72fc1fe65930d4387e) | [report.txt](https://github.com/btw-research/maskstep/blob/51a0431a4127b49a1a8e4b72fc1fe65930d4387e/examples/report.txt) |
| [How little can we move overlapping timeline dots to make them all visible?](https://github.com/btw-research/dotrow/blob/db178e6b41c0e3b4ff769a4b9a2903543ca4432d/APPLICATIONS.md#check-the-movement-budget) | [dotrow](https://github.com/btw-research/dotrow/tree/db178e6b41c0e3b4ff769a4b9a2903543ca4432d) | [index.html](https://github.com/btw-research/dotrow/blob/db178e6b41c0e3b4ff769a4b9a2903543ca4432d/docs/index.html) |
| [How many copies let a finite graph counter compute periodic ring statistics using only pairs of integers?](https://github.com/btw-research/cellrings/blob/7375fbebc08d579470fa2762fbdbc48d297c7b59/APPLICATIONS.md#keep-an-existing-graph-counter) | [cellrings](https://github.com/btw-research/cellrings/tree/7375fbebc08d579470fa2762fbdbc48d297c7b59) | [AGENTS.md](https://github.com/btw-research/cellrings/blob/7375fbebc08d579470fa2762fbdbc48d297c7b59/AGENTS.md#integrate-a-graph-counter) |
| How many integer allocations fit my noisy subset sums if one report can be wrong? | [subset-lists](https://github.com/btw-research/subset-lists/tree/054629c87e091209ab64aca2fc4d48cfef8098a3) | [recover.py](https://github.com/btw-research/subset-lists/blob/054629c87e091209ab64aca2fc4d48cfef8098a3/recover.py) |
| How many proton arrangements fit a periodic box of ice Ih, and how can I pick one? | [iceindex](https://github.com/btw-research/iceindex/tree/8005dc3698419028f65469f09b53f985f5102dd0) | [oracle.py](https://github.com/btw-research/iceindex/blob/8005dc3698419028f65469f09b53f985f5102dd0/oracle.py) |
| [How often does ignoring cell boundaries create false rings in periodic materials?](https://github.com/btw-research/cellrings/blob/7375fbebc08d579470fa2762fbdbc48d297c7b59/APPLICATIONS.md#check-a-ring-histogram) | [cellrings](https://github.com/btw-research/cellrings/tree/7375fbebc08d579470fa2762fbdbc48d297c7b59) | [silicon.csv](https://github.com/btw-research/cellrings/blob/7375fbebc08d579470fa2762fbdbc48d297c7b59/evidence/silicon.csv) |
| I saved every Fourier magnitude. How many samples must I read to tell if a peak exceeded six? | [spectrum-peaks](https://github.com/btw-research/spectrum-peaks/tree/91fad4620eb7eaaddf39a0ad1215720633ece674) | [Packets.lean](https://github.com/btw-research/spectrum-peaks/blob/91fad4620eb7eaaddf39a0ad1215720633ece674/SpectrumPeaks/Packets.lean) |
| [When can storing run lengths take more space than keeping a byte per mask pixel?](https://github.com/btw-research/maskstep/blob/51a0431a4127b49a1a8e4b72fc1fe65930d4387e/APPLICATIONS.md#choose-a-representation) | [maskstep](https://github.com/btw-research/maskstep/tree/51a0431a4127b49a1a8e4b72fc1fe65930d4387e) | [audit.cpp](https://github.com/btw-research/maskstep/blob/51a0431a4127b49a1a8e4b72fc1fe65930d4387e/examples/audit.cpp) |
| [When can two unsigned by signed byte products share a 16-bit accumulator without saturation?](https://github.com/btw-research/roundaudit/blob/71bc6a16968a4af53309c845c91e9c67053f4f76/APPLICATIONS.md#kernel-design) | [roundaudit](https://github.com/btw-research/roundaudit/tree/71bc6a16968a4af53309c845c91e9c67053f4f76) | [Pairs.lean](https://github.com/btw-research/roundaudit/blob/71bc6a16968a4af53309c845c91e9c67053f4f76/formal/Reach/Pairs.lean) |
| [When does replacing two fixed-point rounding steps with one change an output?](https://github.com/btw-research/roundaudit/blob/71bc6a16968a4af53309c845c91e9c67053f4f76/APPLICATIONS.md#rounding-changes) | [roundaudit](https://github.com/btw-research/roundaudit/tree/71bc6a16968a4af53309c845c91e9c67053f4f76) | [Rounding.lean](https://github.com/btw-research/roundaudit/blob/71bc6a16968a4af53309c845c91e9c67053f4f76/formal/Rounding.lean) |
| [Which layers of a quantized ONNX model should I compare on a new CPU?](https://github.com/btw-research/roundaudit/blob/71bc6a16968a4af53309c845c91e9c67053f4f76/APPLICATIONS.md#before-deployment) | [roundaudit](https://github.com/btw-research/roundaudit/tree/71bc6a16968a4af53309c845c91e9c67053f4f76) | [check_export.py](https://github.com/btw-research/roundaudit/blob/71bc6a16968a4af53309c845c91e9c67053f4f76/examples/check_export.py) |
| [Which part of a resized mask must I keep to preserve all its foreground pixels?](https://github.com/btw-research/maskstep/blob/51a0431a4127b49a1a8e4b72fc1fe65930d4387e/APPLICATIONS.md#keep-the-smallest-crop) | [maskstep](https://github.com/btw-research/maskstep/tree/51a0431a4127b49a1a8e4b72fc1fe65930d4387e) | [crop.cpp](https://github.com/btw-research/maskstep/blob/51a0431a4127b49a1a8e4b72fc1fe65930d4387e/examples/crop.cpp) |
| Why does a video sampler choose frame 61 where nearest-even interpolation gives 60? | [first-miss](https://github.com/btw-research/first-miss/tree/c5e3e2d0497664ac26298fb009a2a577a4043ccc) | [grid.py](https://github.com/btw-research/first-miss/blob/c5e3e2d0497664ac26298fb009a2a577a4043ccc/experiments/grid.py) |
<!-- /questions -->

## Try a different input

Here are two short Python checks you can adapt before downloading a project. Each solves a small example under the assumptions of the corresponding record.

### One report may be wrong

Two counters have three reports. One lists possible values of `x`, one lists values of `y` and one lists totals. Any one report can fail. A missing counter reading can put the true value **outside its list**. Keep all the possibilities from each pair of reports.

```python
X, Y, totals = {1, 2}, {2}, {3}
rows = {(x, y) for x in X for y in Y}                 # total may fail
rows |= {(x, t - x) for x in X for t in totals}       # y may fail
rows |= {(t - y, y) for t in totals for y in Y}       # x may fail
for x, y in sorted(rows):
    missed = [k for k, ok in [("x", x in X), ("y", y in Y),
                               ("sum", x + y in totals)] if not ok]
    print((x, y), missed)
```

Expect `(1, 2)` with no misses, `(2, 1)` missing the second reading and `(2, 2)` missing the total. This hand-sized check still works when the project's greedy solver lacks enough reports to run.

### Which pulse did I read?

In `peak-from-magnitudes`, a pulse can start anywhere in a circular buffer. Change the measured site, its possible values and the next site to see which rotations survive and what they predict.

```python
site, allowed, probe = 1, {5}, 16
for pulse in ([6, 5, 5, 2], [3, 7, 4, 4]):
    row = pulse + [0] * 13
    for start in range(17):
        if row[(site - start) % 17] in allowed:
            peak = (start + row.index(max(row))) % 17
            print(pulse, start, peak, row[(probe - start) % 17])
```

The first pulse can start at 0 or 16. Its peak is at the start. The next read gives 0 or 6 respectively. A different pulse family would need a new analysis.

## How search works

```sh
python3 -BS find.py --list
python3 -BS find.py --json "periodic rings"
python3 -BS find.py --json > catalogue.json
```

To skim the first three IDs without printing all the evidence, use

```sh
python3 -BS find.py --json "periodic rings" |
  python3 -BS -c 'import json, sys; print([r["id"] for r in json.load(sys.stdin)[:3]])'
```

The pipeline prints a list. Run `find.py` directly when you need its exit status.

An exact ID, project name or question ranks first. Multiple decisions can point to the same project revision. For example, try `python3 -BS find.py "python recover"` to find the command behind the counter example, or search for `"pairwise clearance"` to check a timeline layout.

For a two- or three-term search, all terms must match. Longer searches need at least three terms and at least 60% of the terms. Two terms must occur together in one group of fields. The problem group includes questions, keywords, claims, assumptions, counterexamples and limits. The component group includes names, IDs, commands, expected output and evidence. Matches can span fields in the same group.

More distinct matches rank higher. Ties favor a keyword covering the same set of terms, then matches in the question, then the largest match within a group, then names, paths and commands, then problem terms and finally file order. A search for `2.85 Å` keeps the decimal together and treats the unit as `angstrom`.

Search ignores common words, splits names like `QLinearMatMul` and tries simple English plural forms. Try `python3 -BS find.py "instruction trace"` to find a limitation. A match can tell you what an experiment **cannot** show.

A single word like “silicon” gives too little context. Try “periodic rings” or browse with `--list`. No match means the index found no close entry. It cannot show that a method is impossible. A search with no matches returns status 1 and an empty JSON array in JSON mode. Invalid arguments or records return status 2.

## Check a result

[entries.json](entries.json) holds stable IDs, commands, expected observations, evidence paths, credit, terms, corrections and open questions. [releases.json](releases.json) supplies the project revisions and SHA-256 digests of the GitHub source archives we downloaded. `--json` joins them and adds full links. An empty corrections list means no correction has been recorded here. A new question is an invitation to investigate.

```sh
python3 -BS check.py
python3 -BS verify.py
python3 -BS find.py --markdown
```

These check local records and search behavior, compare the README table with the data, and print that table. To check a saved archive as well, [download Subset Lists at the recorded revision](https://codeload.github.com/btw-research/subset-lists/tar.gz/054629c87e091209ab64aca2fc4d48cfef8098a3) as `subset-lists.tar.gz`. Then run

```sh
python3 -BS verify.py --archive subset-lists subset-lists.tar.gz
```

The check compares the exact archive bytes, verifies the revision directory and locates the cited files and headings without extracting them. It checks the simple, unindented Markdown headings used here and skips fenced examples and comment blocks. A change in compression can change the archive digest. Investigate a mismatch against the named Git commit before using the file. Check scientific results with the individual project's commands and read what its proof or measurement covers.

## Credit and reuse

If you share a JSON export, include this catalogue's [notice](NOTICE) and credit. The `terms` and `credit` fields in a result cover the linked project.

Nick Oak with OpenAI Codex assistance. These are research artifacts. Inclusion here carries no claim of peer review. Cite the original project at its revision. See [CITATION.cff](CITATION.cff) to cite this index.

- **Software and code examples** use [PolyForm Noncommercial 1.0.0](LICENSE). Educational institutions and public research organizations are permitted regardless of funding. For separate commercial software terms, open a [non-confidential request to connect](https://github.com/btw-research/research/issues). Issues are public.
- **Original writing and catalogue text** use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You may reuse them commercially with credit, a license link and an indication of changes. See [NOTICE](NOTICE) for details. Check each linked project's own license and third-party notices before reuse.
