# btw, research

**Find a question, run the smallest example and see where the answer fails.** This is an offline index of experiments, proofs and code. Each result links to a specific version of a project. **This folder contains the index. The project files are separate.** You can read the evidence on GitHub or search a local copy with Python 3.11 or newer. No packages or account required. The search command writes UTF-8, including when you redirect the results to a file.

## Try a question

You have totals for groups of counters. One report might be wrong. Does that leave a single possible allocation?

```sh
python3 -BS find.py "noisy subset sums"
python3 -BS find.py --id noisy-counter-rows
```

The first search lists `noisy-counter-rows` first. Look for **157 distinct rows** in both outputs. That number comes from 3,000 reports on twelve counters. The second command shows the assumptions, a failure case, the pinned source and a way to check the count.

**Only have this folder?** The two searches above complete the demo. They report a result. To do a calculation here, try the [two-counter example](#one-report-may-be-wrong) below. It uses only three reports and has three answers.

**Want to recompute 157?** You need a separate copy of Subset Lists. [Download the pinned project](#check-a-result), extract it and run the displayed check from there. Every JSON `command` belongs to the project named by `repo`, at `commit`. Some need a build first. Searching this index never executes a project.

The **ID** names a question (`noisy-counter-rows`). The **repo** names the project (`subset-lists`). Search with either name. For `--id` use the question ID.

In a result, **Assumes** tells you which inputs qualify. **Countercheck** shows how an appealing shortcut or a change of assumptions can break the answer.

When you change an example, write down each candidate and check it against every observation. For a count below a deadline, count the successes in each proposed example and see if adding one more miss would exceed the total. For two counters, keep columns for `x`, `y`, their sum and the reports each row misses. For a shifted signal, keep the possible starting positions and what each predicts at the measured site. For a count or a numbered choice, list the possibilities in order from zero. For a binary image stored as alternating run lengths, count runs of both colors. Check the empty result convention as well. When a choice lands exactly halfway between integers, check which neighbor is even.

## Questions

A linked question opens the relevant part of the application guide. **First check** takes you to an example, measurement or argument for that answer. Each link stays on the revision we checked.

<!-- questions -->
| Question | Project | First check |
| --- | --- | --- |
| [Before I have any readings, can the number of group totals alone guarantee a finite list of integer allocations?](https://github.com/btw-research/subset-lists/blob/805b1ee7e723db7edcad7b08283dfcf406ceb4a3/APPLICATIONS.md#bound-the-search-before-collecting-values) | [subset-lists](https://github.com/btw-research/subset-lists/tree/805b1ee7e723db7edcad7b08283dfcf406ceb4a3) | [lists.py](https://github.com/btw-research/subset-lists/blob/805b1ee7e723db7edcad7b08283dfcf406ceb4a3/src/subset_lists/lists.py) |
| [Can I change an ONNX model’s weight encoding without changing its centered values?](https://github.com/btw-research/roundaudit/blob/71bc6a16968a4af53309c845c91e9c67053f4f76/APPLICATIONS.md#comparison-model) | [roundaudit](https://github.com/btw-research/roundaudit/tree/71bc6a16968a4af53309c845c91e9c67053f4f76) | [MODEL.md](https://github.com/btw-research/roundaudit/blob/71bc6a16968a4af53309c845c91e9c67053f4f76/docs/MODEL.md#make-a-control) |
| [Can I combine the lowest stock of each type from different plans for making every total?](https://github.com/btw-research/sumset-thresholds/blob/7d1e845d9fe778f66d40a808c20ba3b82fcde1c0/APPLICATIONS.md#compare-minimum-stock-plans) | [sumset-thresholds](https://github.com/btw-research/sumset-thresholds/tree/7d1e845d9fe778f66d40a808c20ba3b82fcde1c0) | [test_thresholds.py](https://github.com/btw-research/sumset-thresholds/blob/7d1e845d9fe778f66d40a808c20ba3b82fcde1c0/tests/test_thresholds.py) |
| [Can I make equal-magnitude FFT test pulses at different widths using only four-bit samples?](https://github.com/btw-research/spectrum-peaks/blob/af84534488aa81b19de8a917e75f6c6483d696dd/APPLICATIONS.md#design-small-test-pulses) | [spectrum-peaks](https://github.com/btw-research/spectrum-peaks/tree/af84534488aa81b19de8a917e75f6c6483d696dd) | [padding.md](https://github.com/btw-research/spectrum-peaks/blob/af84534488aa81b19de8a917e75f6c6483d696dd/docs/padding.md#how-small-can-the-test-data-be) |
| [Can I reuse the same periodic repeat when I raise the maximum ring length?](https://github.com/btw-research/cellrings/blob/7375fbebc08d579470fa2762fbdbc48d297c7b59/APPLICATIONS.md#set-the-length-cutoff) | [cellrings](https://github.com/btw-research/cellrings/tree/7375fbebc08d579470fa2762fbdbc48d297c7b59) | [supercell.md](https://github.com/btw-research/cellrings/blob/7375fbebc08d579470fa2762fbdbc48d297c7b59/docs/supercell.md) |
| [Can a 64-bit seed reach every proton arrangement in a 128-water cell on the first draw?](https://github.com/btw-research/iceindex/blob/cfbc702dd7d6b5bcce97280aaceb1bb422406cbb/APPLICATIONS.md#cover-the-full-rank-range) | [iceindex](https://github.com/btw-research/iceindex/tree/cfbc702dd7d6b5bcce97280aaceb1bb422406cbb) | [population2.csv](https://github.com/btw-research/iceindex/blob/cfbc702dd7d6b5bcce97280aaceb1bb422406cbb/src/iceindex/data/population2.csv) |
| [Can a sensor that returns only one bit per sample match exact readings when I cannot afford five probes?](https://github.com/btw-research/spectrum-peaks/blob/af84534488aa81b19de8a917e75f6c6483d696dd/APPLICATIONS.md#choose-extra-sample-reads) | [spectrum-peaks](https://github.com/btw-research/spectrum-peaks/tree/af84534488aa81b19de8a917e75f6c6483d696dd) | [README.md](https://github.com/btw-research/spectrum-peaks/blob/af84534488aa81b19de8a917e75f6c6483d696dd/evidence/README.md#choose-the-bit-before-you-read) |
| [Can a signal generator keep every Fourier magnitude yet introduce rare threshold crossings?](https://github.com/btw-research/spectrum-peaks/blob/af84534488aa81b19de8a917e75f6c6483d696dd/APPLICATIONS.md#check-a-signal-generator) | [spectrum-peaks](https://github.com/btw-research/spectrum-peaks/tree/af84534488aa81b19de8a917e75f6c6483d696dd) | [cycles.txt](https://github.com/btw-research/spectrum-peaks/blob/af84534488aa81b19de8a917e75f6c6483d696dd/evidence/cycles.txt) |
| [Can a single straight line rounded down explain my video frame IDs?](https://github.com/btw-research/first-miss/blob/08337776457bc4d6bca92b4d1975deff4f915b94/APPLICATIONS.md#can-one-rounding-rule-explain-my-log) | [first-miss](https://github.com/btw-research/first-miss/tree/08337776457bc4d6bca92b4d1975deff4f915b94) | [grid.py](https://github.com/btw-research/first-miss/blob/08337776457bc4d6bca92b4d1975deff4f915b94/src/grid.py) |
| [Can a three-byte test expose an INT8 inference difference between CPUs without sharing my model?](https://github.com/btw-research/roundaudit/blob/71bc6a16968a4af53309c845c91e9c67053f4f76/APPLICATIONS.md#cpu-migration) | [roundaudit](https://github.com/btw-research/roundaudit/tree/71bc6a16968a4af53309c845c91e9c67053f4f76) | [triplet.json](https://github.com/btw-research/roundaudit/blob/71bc6a16968a4af53309c845c91e9c67053f4f76/evidence/triplet.json) |
| Can cumulative histogram counters settle a latency goal when the exact threshold is missing? | [bucketbracket](https://github.com/btw-research/bucketbracket/tree/eab70b2d2fb813be5a76a24634663808652b90ca) | [ambiguous.jsonl](https://github.com/btw-research/bucketbracket/blob/eab70b2d2fb813be5a76a24634663808652b90ca/examples/ambiguous.jsonl) |
| [Can floating-point increments remove enough recipes to change a mixture design?](https://github.com/btw-research/capslice/blob/a34b4dbc27d84c873603a773387f319818cd5bcf/APPLICATIONS.md#check-a-mixture-design) | [capslice](https://github.com/btw-research/capslice/tree/a34b4dbc27d84c873603a773387f319818cd5bcf) | [README.md](https://github.com/btw-research/capslice/blob/a34b4dbc27d84c873603a773387f319818cd5bcf/evidence/README.md) |
| [Can one bit per sampled position detect the peak of a shifted pulse when ordinary threshold flags miss it?](https://github.com/btw-research/spectrum-peaks/blob/af84534488aa81b19de8a917e75f6c6483d696dd/APPLICATIONS.md#choose-extra-sample-reads) | [spectrum-peaks](https://github.com/btw-research/spectrum-peaks/tree/af84534488aa81b19de8a917e75f6c6483d696dd) | [periodogram.py](https://github.com/btw-research/spectrum-peaks/blob/af84534488aa81b19de8a917e75f6c6483d696dd/experiments/periodogram.py) |
| [Can the number of surviving objects stay constant while a mask resize drops one label and adds another?](https://github.com/btw-research/maskstep/blob/51a0431a4127b49a1a8e4b72fc1fe65930d4387e/APPLICATIONS.md#compare-resize-rules) | [maskstep](https://github.com/btw-research/maskstep/tree/51a0431a4127b49a1a8e4b72fc1fe65930d4387e) | [report.txt](https://github.com/btw-research/maskstep/blob/51a0431a4127b49a1a8e4b72fc1fe65930d4387e/examples/report.txt) |
| [Can the rule for reachable amounts break after every one-item and two-item restock passed?](https://github.com/btw-research/sumset-thresholds/blob/7d1e845d9fe778f66d40a808c20ba3b82fcde1c0/APPLICATIONS.md#look-beyond-the-next-delivery) | [sumset-thresholds](https://github.com/btw-research/sumset-thresholds/tree/7d1e845d9fe778f66d40a808c20ba3b82fcde1c0) | [test_thresholds.py](https://github.com/btw-research/sumset-thresholds/blob/7d1e845d9fe778f66d40a808c20ba3b82fcde1c0/tests/test_thresholds.py) |
| [Did my counter readings contradict each other, or did the greedy solver give up?](https://github.com/btw-research/subset-lists/blob/805b1ee7e723db7edcad7b08283dfcf406ceb4a3/APPLICATIONS.md#investigate-a-refusal) | [subset-lists](https://github.com/btw-research/subset-lists/tree/805b1ee7e723db7edcad7b08283dfcf406ceb4a3) | [designs.txt](https://github.com/btw-research/subset-lists/blob/805b1ee7e723db7edcad7b08283dfcf406ceb4a3/evidence/designs.txt) |
| [How can I check which source frames reached a video processor’s packed output?](https://github.com/btw-research/first-miss/blob/08337776457bc4d6bca92b4d1975deff4f915b94/APPLICATIONS.md#read-the-selected-frames) | [first-miss](https://github.com/btw-research/first-miss/tree/08337776457bc4d6bca92b4d1975deff4f915b94) | [grid-linux.txt](https://github.com/btw-research/first-miss/blob/08337776457bc4d6bca92b4d1975deff4f915b94/evidence/grid-linux.txt) |
| [How can I give every feasible blend a stable ID without listing all the recipes?](https://github.com/btw-research/capslice/blob/a34b4dbc27d84c873603a773387f319818cd5bcf/APPLICATIONS.md#skip-recipes-already-tried) | [capslice](https://github.com/btw-research/capslice/tree/a34b4dbc27d84c873603a773387f319818cd5bcf) | [test_examples.py](https://github.com/btw-research/capslice/blob/a34b4dbc27d84c873603a773387f319818cd5bcf/tests/test_examples.py) |
| [How can I sample 64 of 128 items without repeating a selection from a previous batch?](https://github.com/btw-research/capslice/blob/a34b4dbc27d84c873603a773387f319818cd5bcf/APPLICATIONS.md#choose-64-of-128-items) | [capslice](https://github.com/btw-research/capslice/tree/a34b4dbc27d84c873603a773387f319818cd5bcf) | [test_grid.py](https://github.com/btw-research/capslice/blob/a34b4dbc27d84c873603a773387f319818cd5bcf/tests/test_grid.py) |
| [How can I test whether another counter reconciliation tool returns every compatible row exactly once?](https://github.com/btw-research/subset-lists/blob/805b1ee7e723db7edcad7b08283dfcf406ceb4a3/APPLICATIONS.md#check-an-alternative-solver) | [subset-lists](https://github.com/btw-research/subset-lists/tree/805b1ee7e723db7edcad7b08283dfcf406ceb4a3) | [check_demo.py](https://github.com/btw-research/subset-lists/blob/805b1ee7e723db7edcad7b08283dfcf406ceb4a3/tests/check_demo.py) |
| [How little can we move overlapping timeline dots to make them all visible?](https://github.com/btw-research/dotrow/blob/db178e6b41c0e3b4ff769a4b9a2903543ca4432d/APPLICATIONS.md#check-the-movement-budget) | [dotrow](https://github.com/btw-research/dotrow/tree/db178e6b41c0e3b4ff769a4b9a2903543ca4432d) | [index.html](https://github.com/btw-research/dotrow/blob/db178e6b41c0e3b4ff769a4b9a2903543ca4432d/docs/index.html) |
| [How many copies let a finite graph counter compute periodic ring statistics using only pairs of integers?](https://github.com/btw-research/cellrings/blob/7375fbebc08d579470fa2762fbdbc48d297c7b59/APPLICATIONS.md#keep-an-existing-graph-counter) | [cellrings](https://github.com/btw-research/cellrings/tree/7375fbebc08d579470fa2762fbdbc48d297c7b59) | [AGENTS.md](https://github.com/btw-research/cellrings/blob/7375fbebc08d579470fa2762fbdbc48d297c7b59/AGENTS.md#integrate-a-graph-counter) |
| [How many copies of each stamp value make a rule for missing totals hold at every larger stock?](https://github.com/btw-research/sumset-thresholds/blob/7d1e845d9fe778f66d40a808c20ba3b82fcde1c0/APPLICATIONS.md#test-a-rule-before-restocking) | [sumset-thresholds](https://github.com/btw-research/sumset-thresholds/tree/7d1e845d9fe778f66d40a808c20ba3b82fcde1c0) | [sumset_thresholds.py](https://github.com/btw-research/sumset-thresholds/blob/7d1e845d9fe778f66d40a808c20ba3b82fcde1c0/src/sumset_thresholds.py) |
| [How many distinct checkout amounts can a fixed supply of vouchers cover in a price range?](https://github.com/btw-research/sumset-thresholds/blob/7d1e845d9fe778f66d40a808c20ba3b82fcde1c0/APPLICATIONS.md#count-distinct-checkout-amounts) | [sumset-thresholds](https://github.com/btw-research/sumset-thresholds/tree/7d1e845d9fe778f66d40a808c20ba3b82fcde1c0) | [README.md](https://github.com/btw-research/sumset-thresholds/blob/7d1e845d9fe778f66d40a808c20ba3b82fcde1c0/README.md#check-a-range-near-capacity) |
| [How many ice-rule states survive a zero-winding constraint in the 16-water cell?](https://github.com/btw-research/iceindex/blob/cfbc702dd7d6b5bcce97280aaceb1bb422406cbb/APPLICATIONS.md#choose-a-winding-sector) | [iceindex](https://github.com/btw-research/iceindex/tree/cfbc702dd7d6b5bcce97280aaceb1bb422406cbb) | [population1.csv](https://github.com/btw-research/iceindex/blob/cfbc702dd7d6b5bcce97280aaceb1bb422406cbb/src/iceindex/data/population1.csv) |
| [How many integer allocations fit my noisy subset sums if one report can be wrong?](https://github.com/btw-research/subset-lists/blob/805b1ee7e723db7edcad7b08283dfcf406ceb4a3/APPLICATIONS.md#recover-the-possible-rows) | [subset-lists](https://github.com/btw-research/subset-lists/tree/805b1ee7e723db7edcad7b08283dfcf406ceb4a3) | [recover.py](https://github.com/btw-research/subset-lists/blob/805b1ee7e723db7edcad7b08283dfcf406ceb4a3/src/subset_lists/recover.py) |
| [How many proton arrangements fit a periodic box of ice Ih, and how can I pick one?](https://github.com/btw-research/iceindex/blob/cfbc702dd7d6b5bcce97280aaceb1bb422406cbb/APPLICATIONS.md#return-to-one-arrangement) | [iceindex](https://github.com/btw-research/iceindex/tree/cfbc702dd7d6b5bcce97280aaceb1bb422406cbb) | [oracle.py](https://github.com/btw-research/iceindex/blob/cfbc702dd7d6b5bcce97280aaceb1bb422406cbb/tests/oracle.py) |
| [How many sample lookups do I actually pay for if a peak detector can stop early?](https://github.com/btw-research/spectrum-peaks/blob/af84534488aa81b19de8a917e75f6c6483d696dd/APPLICATIONS.md#choose-extra-sample-reads) | [spectrum-peaks](https://github.com/btw-research/spectrum-peaks/tree/af84534488aa81b19de8a917e75f6c6483d696dd) | [read_trace.py](https://github.com/btw-research/spectrum-peaks/blob/af84534488aa81b19de8a917e75f6c6483d696dd/examples/read_trace.py) |
| [How often can a randomized pulse classifier be right with too few sample reads for certainty?](https://github.com/btw-research/spectrum-peaks/blob/af84534488aa81b19de8a917e75f6c6483d696dd/APPLICATIONS.md#set-a-budget-when-errors-are-allowed) | [spectrum-peaks](https://github.com/btw-research/spectrum-peaks/tree/af84534488aa81b19de8a917e75f6c6483d696dd) | [packets.py](https://github.com/btw-research/spectrum-peaks/blob/af84534488aa81b19de8a917e75f6c6483d696dd/src/packets.py) |
| [How often does ignoring cell boundaries create false rings in periodic materials?](https://github.com/btw-research/cellrings/blob/7375fbebc08d579470fa2762fbdbc48d297c7b59/APPLICATIONS.md#check-a-ring-histogram) | [cellrings](https://github.com/btw-research/cellrings/tree/7375fbebc08d579470fa2762fbdbc48d297c7b59) | [silicon.csv](https://github.com/btw-research/cellrings/blob/7375fbebc08d579470fa2762fbdbc48d297c7b59/evidence/silicon.csv) |
| [I saved every Fourier magnitude. How many samples must I read to tell if a peak exceeded six?](https://github.com/btw-research/spectrum-peaks/blob/af84534488aa81b19de8a917e75f6c6483d696dd/APPLICATIONS.md#audit-a-recorder) | [spectrum-peaks](https://github.com/btw-research/spectrum-peaks/tree/af84534488aa81b19de8a917e75f6c6483d696dd) | [Packets.lean](https://github.com/btw-research/spectrum-peaks/blob/af84534488aa81b19de8a917e75f6c6483d696dd/SpectrumPeaks/Packets.lean) |
| [What occupation vector does a saved state ID identify for particles on capped sites?](https://github.com/btw-research/capslice/blob/a34b4dbc27d84c873603a773387f319818cd5bcf/APPLICATIONS.md#recover-a-particle-state) | [capslice](https://github.com/btw-research/capslice/tree/a34b4dbc27d84c873603a773387f319818cd5bcf) | [occupations.py](https://github.com/btw-research/capslice/blob/a34b4dbc27d84c873603a773387f319818cd5bcf/examples/occupations.py) |
| [When can storing run lengths take more space than keeping a byte per mask pixel?](https://github.com/btw-research/maskstep/blob/51a0431a4127b49a1a8e4b72fc1fe65930d4387e/APPLICATIONS.md#choose-a-representation) | [maskstep](https://github.com/btw-research/maskstep/tree/51a0431a4127b49a1a8e4b72fc1fe65930d4387e) | [audit.cpp](https://github.com/btw-research/maskstep/blob/51a0431a4127b49a1a8e4b72fc1fe65930d4387e/examples/audit.cpp) |
| [When can two unsigned by signed byte products share a 16-bit accumulator without saturation?](https://github.com/btw-research/roundaudit/blob/71bc6a16968a4af53309c845c91e9c67053f4f76/APPLICATIONS.md#kernel-design) | [roundaudit](https://github.com/btw-research/roundaudit/tree/71bc6a16968a4af53309c845c91e9c67053f4f76) | [Pairs.lean](https://github.com/btw-research/roundaudit/blob/71bc6a16968a4af53309c845c91e9c67053f4f76/formal/Reach/Pairs.lean) |
| [When does batching GenIce3 exports save time while keeping the same GROMACS files?](https://github.com/btw-research/iceindex/blob/cfbc702dd7d6b5bcce97280aaceb1bb422406cbb/APPLICATIONS.md#replay-a-genice3-seed-batch) | [iceindex](https://github.com/btw-research/iceindex/tree/cfbc702dd7d6b5bcce97280aaceb1bb422406cbb) | [paired.csv](https://github.com/btw-research/iceindex/blob/cfbc702dd7d6b5bcce97280aaceb1bb422406cbb/evidence/paired.csv) |
| [When does replacing two fixed-point rounding steps with one change an output?](https://github.com/btw-research/roundaudit/blob/71bc6a16968a4af53309c845c91e9c67053f4f76/APPLICATIONS.md#rounding-changes) | [roundaudit](https://github.com/btw-research/roundaudit/tree/71bc6a16968a4af53309c845c91e9c67053f4f76) | [Rounding.lean](https://github.com/btw-research/roundaudit/blob/71bc6a16968a4af53309c845c91e9c67053f4f76/formal/Rounding.lean) |
| [Which layers of a quantized ONNX model should I compare on a new CPU?](https://github.com/btw-research/roundaudit/blob/71bc6a16968a4af53309c845c91e9c67053f4f76/APPLICATIONS.md#before-deployment) | [roundaudit](https://github.com/btw-research/roundaudit/tree/71bc6a16968a4af53309c845c91e9c67053f4f76) | [check_export.py](https://github.com/btw-research/roundaudit/blob/71bc6a16968a4af53309c845c91e9c67053f4f76/examples/check_export.py) |
| [Which marker bit should I check for a known frame selection error?](https://github.com/btw-research/first-miss/blob/08337776457bc4d6bca92b4d1975deff4f915b94/APPLICATIONS.md#guard-a-known-tie) | [first-miss](https://github.com/btw-research/first-miss/tree/08337776457bc4d6bca92b4d1975deff4f915b94) | [Grid.lean](https://github.com/btw-research/first-miss/blob/08337776457bc4d6bca92b4d1975deff4f915b94/formal/Mapping/Grid.lean) |
| [Which part of a resized mask must I keep to preserve all its foreground pixels?](https://github.com/btw-research/maskstep/blob/51a0431a4127b49a1a8e4b72fc1fe65930d4387e/APPLICATIONS.md#keep-the-smallest-crop) | [maskstep](https://github.com/btw-research/maskstep/tree/51a0431a4127b49a1a8e4b72fc1fe65930d4387e) | [crop.cpp](https://github.com/btw-research/maskstep/blob/51a0431a4127b49a1a8e4b72fc1fe65930d4387e/examples/crop.cpp) |
| [Which totals can I make from a fixed stock of stamps, and how many different totals are there?](https://github.com/btw-research/sumset-thresholds/blob/7d1e845d9fe778f66d40a808c20ba3b82fcde1c0/APPLICATIONS.md#check-what-you-can-make-today) | [sumset-thresholds](https://github.com/btw-research/sumset-thresholds/tree/7d1e845d9fe778f66d40a808c20ba3b82fcde1c0) | [totals.py](https://github.com/btw-research/sumset-thresholds/blob/7d1e845d9fe778f66d40a808c20ba3b82fcde1c0/examples/totals.py) |
| [Why does a clip pass a frame sampling check only after I subtract its starting frame?](https://github.com/btw-research/first-miss/blob/08337776457bc4d6bca92b4d1975deff4f915b94/APPLICATIONS.md#check-where-frame-numbering-starts) | [first-miss](https://github.com/btw-research/first-miss/tree/08337776457bc4d6bca92b4d1975deff4f915b94) | [check_grid.py](https://github.com/btw-research/first-miss/blob/08337776457bc4d6bca92b4d1975deff4f915b94/tests/check_grid.py) |
| [Why does a video sampler choose frame 61 where nearest-even interpolation gives 60?](https://github.com/btw-research/first-miss/blob/08337776457bc4d6bca92b4d1975deff4f915b94/APPLICATIONS.md#check-a-sampler-change) | [first-miss](https://github.com/btw-research/first-miss/tree/08337776457bc4d6bca92b4d1975deff4f915b94) | [grid.py](https://github.com/btw-research/first-miss/blob/08337776457bc4d6bca92b4d1975deff4f915b94/experiments/grid.py) |
| [Will padding a circular buffer to the next FFT length help a detector identify an overload?](https://github.com/btw-research/spectrum-peaks/blob/af84534488aa81b19de8a917e75f6c6483d696dd/APPLICATIONS.md#check-an-fft-length-change) | [spectrum-peaks](https://github.com/btw-research/spectrum-peaks/tree/af84534488aa81b19de8a917e75f6c6483d696dd) | [order.txt](https://github.com/btw-research/spectrum-peaks/blob/af84534488aa81b19de8a917e75f6c6483d696dd/evidence/order.txt) |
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
  python3 -BS -c 'import json, sys; print([r["id"] for r in json.load(sys.stdin.buffer)[:3]])'
```

The pipeline prints a list. Run `find.py` directly when you need its exit status.

Search the full records before ruling a question out. For example, “occupation number basis” appears in the keywords even though the table asks about particles on capped sites. An exact ID, project name or question ranks first. Multiple decisions can point to the same project revision. For example, try `python3 -BS find.py "python recover"` to find the command behind the counter example, or search for `"pairwise clearance"` to check a timeline layout.

For a two- or three-term search, all terms must match. Longer searches need at least three terms and at least 60% of the terms. Two terms must occur together in one group of fields. The problem group includes questions, keywords, claims, assumptions, counterexamples and limits. The component group includes names, IDs, commands, expected output and evidence. Matches can span fields in the same group.

More distinct matches rank higher. Ties favor a keyword covering the same set of terms, then a phrase inside a keyword, then matches in the question, then the largest match within a group, then names, paths and commands, then problem terms and finally file order. A search for `2.85 Å` keeps the decimal together. `2.85Å`, `2.85 angstroms` and `2.85 ångström` find the same measurement. Use a UTF-8 terminal for non-ASCII input. For a whole number or decimal followed by angstroms, nm, pm, bits, ms or Hz, search requires the same number and unit together. For example, `16-bit`, `16bit` and `16 bit` all ask for the same width. Search does no conversions. It can still find the right words in the wrong context. Read the assumptions before using a result.

Search ignores common words and tries simple English plural forms. It indexes both `QLinearMatMul` and the parts of that name. The full name contributes one query term. A compound keyword like `QLinearMatMul` can also match by itself. Try `python3 -BS find.py "instruction trace"` to find a limitation. A match can tell you what an experiment **cannot** show.

A single word like “silicon” gives too little context. Try “periodic rings” or browse with `--list`. No match means the index found no close entry. It cannot show that a method is impossible. A search with no matches returns status 1 and an empty JSON array in JSON mode. Invalid arguments or records return status 2.

## Check a result

[entries.json](entries.json) holds stable IDs, commands, expected observations, evidence paths, credit, terms, corrections and open questions. [releases.json](releases.json) supplies the project revisions and SHA-256 digests of the GitHub source archives we downloaded. `--json` joins them and adds full links. An empty corrections list means no correction has been recorded here. A new question is an invitation to investigate.

```sh
python3 -BS check.py
python3 -BS verify.py
python3 -BS find.py --markdown
```

These check local records and search behavior, compare the README table with the data, and print that table. To check a saved archive as well, [download Subset Lists at the recorded revision](https://codeload.github.com/btw-research/subset-lists/tar.gz/805b1ee7e723db7edcad7b08283dfcf406ceb4a3) as `subset-lists.tar.gz`. Then run

```sh
python3 -BS verify.py --archive subset-lists subset-lists.tar.gz
```

This checks the records in this checkout. A separately saved JSON export can change independently. The archive check compares the exact archive bytes, verifies the revision directory and locates the cited files and headings without extracting them. It checks the simple, unindented Markdown headings used here and skips fenced examples and comment blocks. A change in compression can change the archive digest. Investigate a mismatch against the named Git commit before using the file. Check scientific results with the individual project's commands and read what its proof or measurement covers.

## Credit and reuse

If you share a JSON export, include this catalogue's [notice](NOTICE) and credit. The `terms` and `credit` fields in a result cover the linked project.

Nick Oak with OpenAI Codex assistance. These are research artifacts. Inclusion here carries no claim of peer review. Cite the original project at its revision. See [CITATION.cff](CITATION.cff) to cite this index.

- **Software and code examples** use [PolyForm Noncommercial 1.0.0](LICENSE). Educational institutions and public research organizations are permitted regardless of funding. For separate commercial software terms, open a [non-confidential request to connect](https://github.com/btw-research/research/issues). Issues are public.
- **Original writing and catalogue text** use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You may reuse them commercially with credit, a license link and an indication of changes. See [NOTICE](NOTICE) for details. Check each linked project's own license and third-party notices before reuse.
