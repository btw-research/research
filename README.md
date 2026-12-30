# btw, research

**Find a question, run the smallest example and see where the answer fails.** This is an offline index of experiments, proofs and code. Each result links to a specific version of a project. You can read the evidence on GitHub or search a local copy with Python 3.11 or newer. No packages or account required.

## Try a question

You have totals for groups of counters. One report might be wrong. Does that leave a single possible allocation?

```sh
python3 -BS find.py "noisy subset sums"
python3 -BS find.py --id noisy-counter-rows
```

The first result should be `noisy-counter-rows`. In the example, **157 different allocations fit**, including the original. The second command gives the assumptions, a failure case, the pinned source and a command for checking that number. Follow the source link and run the command in that project's directory after its setup steps. Searching this index never executes a project.

The **ID** names a question (`noisy-counter-rows`). The **repo** names the project (`subset-lists`). Search with either name. For `--id` use the question ID.

In a result, **Assumes** tells you which inputs qualify. **Countercheck** shows how an appealing shortcut or a change of assumptions can break the answer.

When you change an example, write down each candidate and check it against every observation. For two counters, keep columns for `x`, `y`, their sum and the reports each row misses. For a shifted signal, keep the possible starting positions and what each predicts at the measured site. This separates a lucky observation from a guarantee that works for every input.

## Questions

<!-- questions -->
| Question | Project | First check |
| --- | --- | --- |
| Does a bond path that returns to the same atom number close in the same periodic cell? | [cellrings](https://github.com/btw-research/cellrings/tree/78628e0a632ac774f43ece8ca060dc0cca692dc1) | [frame2490.py](https://github.com/btw-research/cellrings/blob/78628e0a632ac774f43ece8ca060dc0cca692dc1/examples/frame2490.py) |
| How many integer allocations fit my noisy subset sums if one report can be wrong? | [subset-lists](https://github.com/btw-research/subset-lists/tree/054629c87e091209ab64aca2fc4d48cfef8098a3) | [recover.py](https://github.com/btw-research/subset-lists/blob/054629c87e091209ab64aca2fc4d48cfef8098a3/recover.py) |
| I saved every Fourier magnitude. How many samples must I read to tell if a peak exceeded six? | [spectrum-peaks](https://github.com/btw-research/spectrum-peaks/tree/91fad4620eb7eaaddf39a0ad1215720633ece674) | [Packets.lean](https://github.com/btw-research/spectrum-peaks/blob/91fad4620eb7eaaddf39a0ad1215720633ece674/SpectrumPeaks/Packets.lean) |
| Why might swapping input bytes change an INT8 inference result when the exact dot product stays the same? | [roundaudit](https://github.com/btw-research/roundaudit/tree/65bf615d793b872d2bd6a21427dbb5cd12b3794c) | [triplet.json](https://github.com/btw-research/roundaudit/blob/65bf615d793b872d2bd6a21427dbb5cd12b3794c/evidence/triplet.json) |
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

An exact ID, project name or question ranks first. Other results share words with the question, identifiers, keywords, claim or assumptions. More distinct matches in those fields rank higher. Ties favor words in the question, identifiers and keywords. The search also checks limits and counterexamples, giving those matches lower priority. Remaining ties follow file order.

Search ignores common words, splits names like `QLinearMatMul` and tries simple English plural forms. Try `python3 -BS find.py "instruction trace"` to find a limitation. A match can tell you what an experiment **cannot** show.

A result for “silicon” may measure rings in a bond network even if your question was about a chip. Look at the matched words, assumptions and limit. A narrow query can also miss a useful project. Try `--list` to browse. A search with no matches returns status 1 and an empty JSON array in JSON mode. Invalid arguments or records return status 2.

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

The check compares the exact archive bytes, verifies the revision directory and locates the cited files and headings without extracting them. A change in compression can change the archive digest. Investigate a mismatch against the named Git commit before using the file. Check scientific results with the individual project's commands and read what its proof or measurement covers.

## Credit and reuse

If you share a JSON export, include this catalogue's [notice](NOTICE) and credit. The `terms` and `credit` fields in a result cover the linked project.

Nick Oak with OpenAI Codex assistance. These are research artifacts. Inclusion here carries no claim of peer review. Cite the original project at its revision. See [CITATION.cff](CITATION.cff) to cite this index.

- **Software and code examples** use [PolyForm Noncommercial 1.0.0](LICENSE). Educational institutions and public research organizations are permitted regardless of funding. For separate commercial software terms, open a [non-confidential request to connect](https://github.com/btw-research/research/issues). Issues are public.
- **Original writing and catalogue text** use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You may reuse them commercially with credit, a license link and an indication of changes. See [NOTICE](NOTICE) for details. Check each linked project's own license and third-party notices before reuse.
