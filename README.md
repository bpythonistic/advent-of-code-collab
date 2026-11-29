# advent-of-code-collab

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

[Advent of Code](https://adventofcode.com/) solutions written with minimal AI
assistance using [Pixi](https://pixi.prefix.dev/latest/).

## Overview

This repository is a language-agnostic, collaborative space for solving Advent
of Code puzzles. The goal is to sharpen problem-solving skills through
human-driven algorithm design and clean implementations—in **any programming
language you choose**—using [Pixi](https://pixi.prefix.dev/latest/) for fast,
reproducible environment and dependency management.

## Branching & Collaboration Model

To keep the core repository clean and easy to start from:

- **`main` Branch (Core Template Only):** The `main` branch is protected (pull
  requests only) and maintained by the core developer(s). It **does not contain
  any puzzle solutions**. Instead, it serves as a clean starting point
  containing example `pixi.toml` files, documentation, and recommended folder
  layouts for several popular programming languages.
- **For Community Members (Fork & Discuss):**
  1. **Fork** this repository to your own GitHub account.
  2. Create a branch from `main` named `<username>/<language>` (e.g.,
     `octocat/python`).
  3. Add your puzzle solutions in separate daily folders following the
     repository structure below.
  4. Share links to your solutions, benchmarks, and lessons learned in the core
     repository's
     **[Discussions](https://github.com/bpythonistic/advent-of-code-collab/discussions)**
     tab!
- **For Core Collaborators:** Create your personal branch directly from `main`
  named `<username>/<language>` and keep all of your puzzle solutions on that
  branch.
- **Suggestions & Core Improvements:** If you have ideas for improving the
  starter templates, adding a recommended folder layout for another language, or
  updating documentation, please open an
  **[Issue](https://github.com/bpythonistic/advent-of-code-collab/issues)** or
  submit a **Pull Request** targeting `main`.

## Repository Structure

### On `main` (Starter Template)

```text
advent-of-code-collab/
├── .gitignore          # Ignores personal puzzle inputs and local environments
├── LICENSE             # MIT License
├── README.md
├── puzzles/            # See next section for details
├── starter_templates/
│   ├── python/         # Example Pixi manifest (pixi.toml) for Python dev
│   ├── rust/           # Example Pixi manifest (pixi.toml) for Rust dev
│   ├── cpp/            # Example Pixi manifest (pixi.toml) for C++ dev
│   ├── golang/         # Example Pixi manifest (pixi.toml) for Go dev
│   └── typescript/     # Example Pixi manifest (pixi.toml) for TypeScript dev
```

_(You are welcome to use any other programming language supported by Pixi)_

### On Your `<username>/<language>` Branch

Organize each day's puzzle into its own folder inside your `puzzles` directory:

```text
puzzles/
├── 2026/
│   ├── day01/
│   │   ├── solution.<ext>
│   │   └── test_solution.<ext>
│   └── day02/
│   │   ├── solution.<ext>
│   │   └── test_solution.<ext>
│   └── ...
```

## Prerequisites

- [Git](https://git-scm.com/)
- [Pixi](https://pixi.prefix.dev/latest/installation/) installed on your machine

Verify your Pixi installation:

```bash
pixi --version
```

## Getting Started

1. **Fork the repository** on GitHub (via
   `https://github.com/bpythonistic/advent-of-code-collab`), then clone your
   fork locally:

   ```bash
   git clone https://github.com/<your-username>/advent-of-code-collab.git
   cd advent-of-code-collab
   ```

   _(Core collaborators can clone
   `https://github.com/bpythonistic/advent-of-code-collab.git` directly.)_

2. **Create your language-specific solution branch from `main`:**

   ```bash
   git checkout -b <your-username>/<language>
   ```

3. **Configure your Pixi environment:**

   Customize the starter template `pixi.toml` for the programming language and
   tools you want to use, then install the environment:

   ```bash
   pixi install
   ```

4. **Run your solutions and tests:**

   Create Pixi tasks and run them inside your managed environment:

   ```bash
   pixi run <your-run-command>
   ```

## Puzzle Inputs & Copyright

In accordance with the
[Advent of Code FAQ](https://adventofcode.com/about#faq_copying), personal
puzzle inputs and verbatim puzzle text are **not** committed to this repository.

- Save your personal input locally (e.g., `input.txt` inside the corresponding
  day's directory).
- The included `.gitignore` automatically ignores common input file patterns
  (such as `input.txt`, `**/input*.txt`, and `*.in`).
- Small example inputs from the puzzle descriptions may be used in unit tests to
  verify solutions.

## AI Policy ("Minimal AI Assistance")

To keep the focus on learning and human-driven problem-solving:

- **Encouraged:** Reading official documentation, syntax lookups, debugging
  environment/Pixi tooling issues, and post-solve code review or refactoring
  discussions.
- **Avoided:** Pasting puzzle prompts into LLMs, generating core solution logic
  with AI, or relying on inline AI autocomplete to write algorithms.

## Community & Discussions

Use the core repository's
**[Discussions](https://github.com/bpythonistic/advent-of-code-collab/discussions)**
tab to:

- Share links to your `<username>/<language>` branch or specific daily
  solutions.
- Compare algorithms, data structures, and time/space complexity across
  different languages.
- Swap tips on configuring Pixi for different ecosystems.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file
for details.
