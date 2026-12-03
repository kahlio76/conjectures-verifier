# Conjectures Verifier

Lean 4 tooling for working with Google DeepMind's
[Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) repository.

- `lean/CatalogExtractor.lean`: `catalog_extractor`, which extracts the catalog of problems and their attributes
- `lean/TaskInspector.lean`: `task_inspector`, which inspects a single task
- `lean/TaskSupport.lean`: shared support code
- `lean/TestFixtures/`: fixtures for testing
- `kit/`: `gen_bench.py` generates a kernel performance benchmark from Erdős–Turán Sidon sets

## Setup

    git clone https://github.com/google-deepmind/formal-conjectures vendor/formal-conjectures
    lake build

The toolchain is pinned in `lean-toolchain`.
