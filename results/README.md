# Results and counters

The original role-specific development and final evidence trees are supplied as exact byte copies. Each role's final-evidence/SHA256SUMS.txt covers two files (ledger and metadata), four total final raw manifest entries. Each dev-evidence/SHA256SUMS.txt covers the role's development ledger, metadata and separate slot files, 36 entries total. No results were changed or rerun.

accepted-results-108-slots.csv has 108 rows × 26 columns, transcribed from the frozen candidate ledger and family mapping; 2,808 cells independently reconciled. The CSV omits witness vectors, which remain in the exact ledgers. final-analysis.json has the accepted full read-only analysis, adverse-rows.jsonl includes all 72 adverse comparisons, not only favourable observations. ../verification/oracle-verification.json records the originally sealed reference-only read-only verification.

## CSV dictionary
- slot: original ordered evaluation position; id: opaque graph identifier; family: predeclared construction stratum; n and m: vertices and undirected edges; method A = ascending label, B = original degree descending then label, C = minimum legal colours then label; decision SAT/UNSAT.
- solver_ns: observed slot time, nanoseconds; includes per-instance preprocessing, descriptive only. 
- nodes: legal DFS entries including root and terminal; internal_states: nonterminal legal states; trials: attempted colours; assignments: legal child entries; backtracks: legal assignments undone after UNSAT child return; selector_inspections: examined candidate labels including assigned skips.
- branch_neighbor_inspections, branch_color_comparisons: visited adjacency entries and assigned-colour comparisons respectively. mrv_scores and mrv_probes: dynamic candidate scores and three probes per score; heuristic_neighbor_inspections and heuristic_color_comparisons: corresponding heuristic-only work; mrv_key_comparisons: logical best-key comparisons.
- degree_entries, sort_comparisons and sort_shifts: static-ordering overhead. inclusive_inspections and inclusive_comparisons: each respective branch plus heuristic count. These are not a sum of unlike operations, hardware instructions, or energy.

Raw final evidence metadata includes observed campaign duration separate from summed solver time. The 36 graphs are not all independent due to three relabel pairs; the 108 method slots are not 108 independent observations. A negative hypothesis is compatible with technically correct execution. See paper sections 4–11 for exact finite-work and measurement semantics.
