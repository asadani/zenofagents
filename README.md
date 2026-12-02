# zenofagents

[![CI](https://github.com/asadani/zenofagents/actions/workflows/ci.yml/badge.svg)](https://github.com/asadani/zenofagents/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/zenofagents)](https://pypi.org/project/zenofagents/)

### The Zen of Agents: principles for deciding what an AI agent may do on its own.

The hard part of an agent isn't what it can do; it's what it should be allowed to do. These principles cover scope, autonomy, oversight and delegation.

`import this` gave Python a shared mindset. `import zenofagents` does the same for this corner of AI engineering: 12 short principles you can remember, cite by number and argue about.

```bash
pip install zenofagents         # or: uv pip install zenofagents / uv add zenofagents
uvx zenofagents --random        # run the CLI without installing (uv)
```

```python
>>> import zenofagents
The Zen of Agents, by Anuj Sadani

1. If a workflow will do, don't build an agent.
2. Define done before you begin.
...
```

---

## The principles

Numbers are stable across releases, so "see principle 3" in a review always means the same thing.

### Scope
1. If a workflow will do, don't build an agent.
2. Define done before you begin.
3. Start narrow; earn breadth.

### Autonomy
4. Autonomy should shrink as stakes grow.
5. A visible plan is better than a surprising result.
6. An honest "I'm stuck" is better than a confident guess.

### Oversight
7. Pre-approve the routine; escalate the exceptional.
8. Accountability can't be delegated.
9. Partial and honest is better than complete and wrong.

### Delegation
10. Delegate with a contract, not a hope.
11. Each extra agent should earn its cost.
12. Delegation can narrow authority, never widen it.

Every principle comes with an explanation and a concrete do/don't example: `zenofagents --examples`.

---

## Usage

### On import

```python
import zenofagents               # prints the principles
from zenofagents import verbose  # prints them with explanations
```

Set `ZENOFAGENTS_QUIET=1` to import without printing.

### Command line

```bash
zenofagents               # the principles
zenofagents --verbose     # with explanations
zenofagents --examples    # with a do/don't example for each
zenofagents --themes      # grouped by theme
zenofagents -n 3          # one principle in full
zenofagents --random      # one at random: a daily reminder for your shell profile
zenofagents --checklist   # Markdown checklist for PRs and agent instructions
zenofagents --json        # machine-readable
```

`python -m zenofagents` works the same way.

### As data

```python
import os; os.environ["ZENOFAGENTS_QUIET"] = "1"
import zenofagents

zenofagents.get(3).text            # "Start narrow; earn breadth."
zenofagents.by_theme("scope")    # list of Principle objects
[p.text for p in zenofagents.PRINCIPLES]
```

---

## Putting it into your workflow

A slogan is not a process. The principles help most where decisions are made:

- **Pull requests.** Paste `zenofagents --checklist` into `.github/pull_request_template.md`. Reviewers can then point to a principle by number.
- **Coding agents.** Add the checklist (or `zenofagents --themes`) to `AGENTS.md`, `CLAUDE.md` or your editor's rules file, so your agent works by the same standard you review by.
- **Onboarding.** `zenofagents --examples` is a short read for anyone new to the team's approach.

---

## What this is, and isn't

- It **is** a compact, opinionated philosophy and a shared vocabulary for teams.
- It **isn't** a linter, a framework or a replacement for engineering judgment.
- It's **vendor-neutral**: no principle depends on a particular model, framework or vendor.

---

## Contributing

The principles should evolve through discussion, not by decree. Propose a new principle, a rewording or a better example by opening an issue. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
