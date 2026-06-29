# Study Bible MCP Skill

A CLI skill wrapping the [djayatillake/studybible-mcp](https://github.com/djayatillake/studybible-mcp) server — 18 scholarly Bible study tools, exposed as on-demand CLI subcommands. No MCP server registration, no long-lived process. Each call opens a fresh SSE session to the remote endpoint and tears it down when done.

**Author:** Karl Kenneth Alibuas · [OpenLumin](https://github.com/kalib-code)

---

## What you get

The remote server wraps a ~600MB SQLite DB built from:

- **STEPBible** (Tyndale House, Cambridge) — Greek/Hebrew texts with morphology, Strong's, brief lexicons (CC BY 4.0)
- **Liddell-Scott-Jones** (LSJ) — full Greek lexicon
- **Brown-Driver-Briggs** (BDB) — full Hebrew lexicon (public domain)
- **Abbott-Smith** — NT-focused Greek lexicon (public domain)
- **BibleAquifer** — Tyndale Study Notes, Bible Dictionary, UW + SIL Translation Notes, FIA Key Terms (CC BY-SA 4.0)
- **ACAI** — entity annotations (CC BY-SA 4.0)
- **Theographic Bible Metadata** — genealogy, events, places
- **ANE context** — 87 entries across 12 dimensions × 9 periods
- **Hermeneutics** — Fee & Stuart, *How to Read the Bible for All Its Worth*

## Requirements

- Python 3.10+
- [`uv`](https://docs.astral.sh/uv/) — auto-installs the `mcp` Python package on first invocation, no manual setup
- Internet access to `https://studybible-mcp.fly.dev`

---

## Installation

Pick the agent(s) you use. Each install is one shell command. Symlinks are recommended so updates flow through with a single `git pull`.

### Mavis / MiniMax Code

Mavis (a.k.a. **MiniMax Code**) reads skills from `~/.mavis/skills/<name>/SKILL.md`.

```bash
git clone https://github.com/kalib-code/studybible-mcp-skill.git /tmp/studybible-mcp-skill
ln -sfn /tmp/studybible-mcp-skill ~/.mavis/skills/studybible
```

Or as a copy (no symlink):

```bash
git clone https://github.com/kalib-code/studybible-mcp-skill.git ~/.mavis/skills/studybible
```

### Claude Code

Claude Code reads skills from `~/.claude/skills/<name>/SKILL.md`.

```bash
git clone https://github.com/kalib-code/studybible-mcp-skill.git /tmp/studybible-mcp-skill
ln -sfn /tmp/studybible-mcp-skill ~/.claude/skills/studybible
```

Or as a copy:

```bash
git clone https://github.com/kalib-code/studybible-mcp-skill.git ~/.claude/skills/studybible
```

### Codex

OpenAI Codex CLI reads skills from `~/.codex/skills/<name>/SKILL.md`.

```bash
git clone https://github.com/kalib-code/studybible-mcp-skill.git /tmp/studybible-mcp-skill
ln -sfn /tmp/studybible-mcp-skill ~/.codex/skills/studybible
```

Or as a copy:

```bash
git clone https://github.com/kalib-code/studybible-mcp-skill.git ~/.codex/skills/studybible
```

### Install for all three at once

```bash
REPO=/tmp/studybible-mcp-skill
git clone https://github.com/kalib-code/studybible-mcp-skill.git "$REPO"
mkdir -p ~/.mavis/skills ~/.claude/skills ~/.codex/skills
ln -sfn "$REPO" ~/.mavis/skills/studybible
ln -sfn "$REPO" ~/.claude/skills/studybible
ln -sfn "$REPO" ~/.codex/skills/studybible
```

### Update

```bash
cd /tmp/studybible-mcp-skill  # or wherever you cloned it
git pull
```

The symlinks make every agent pick up the new version with no further work.

---

## Quick start

```bash
# Look up a verse with Greek/Hebrew
uv run --with mcp ~/.mavis/skills/studybible/scripts/studybible verse "John 3:16" --pretty

# Word study (Strong's number)
uv run --with mcp ~/.mavis/skills/studybible/scripts/studybible word G26 --pretty

# Cross-references (4 datasets, tier-ranked)
uv run --with mcp ~/.mavis/skills/studybible/scripts/studybible refs --reference "Romans 8:28" --limit 8 --pretty

# Family tree
uv run --with mcp ~/.mavis/skills/studybible/scripts/studybible genealogy David --generations 5 --pretty

# List all 18 subcommands
uv run --with mcp ~/.mavis/skills/studybible/scripts/studybible --help
```

From Claude Code or Codex, swap `~/.mavis/skills/studybible/scripts/studybible` for the path under your agent's skills directory — they all resolve to the same file via symlink:

```bash
uv run --with mcp ~/.claude/skills/studybible/scripts/studybible verse "John 3:16" --pretty
uv run --with mcp ~/.codex/skills/studybible/scripts/studybible verse "John 3:16" --pretty
```

The `uv run --with mcp` form auto-installs the `mcp` package into a uv-managed cache on first call (no global pip install, no virtualenv juggling). Subsequent calls reuse the cache.

---

## Subcommands (18 tools)

| Subcommand | MCP tool | What it does |
|---|---|---|
| `verse` | `lookup_verse` | Verse with English + Greek/Hebrew + Strong's |
| `word` | `word_study` | Greek/Hebrew word deep-dive (LSJ/BDB + Abbott-Smith) |
| `search` | `search_lexicon` | Find Greek/Hebrew words for an English concept |
| `refs` | `get_cross_references` | Cross-refs by verse (4 datasets) or by theme (6) |
| `name` | `lookup_name` | Person, place, or thing lookup with ACAI enrichment |
| `morphology` | `parse_morphology` | Explain a morphology code (V-AAI-3S, etc.) |
| `strongs` | `search_by_strongs` | Find verses containing a Strong's number |
| `notes` | `get_study_notes` | Aquifer study notes + UW + SIL translation notes |
| `dictionary` | `get_bible_dictionary` | Tyndale Bible Dictionary (500+ articles) |
| `key-term` | `get_key_terms` | FIA Key Terms (200+ theological terms) |
| `genealogy` | `explore_genealogy` | Trace ancestry/descendants |
| `person-events` | `explore_person_events` | Timeline of a person's life |
| `place` | `explore_place` | Full biblical history of a location |
| `connection` | `find_connection` | Relationship path between two people |
| `people` | `people_in_passage` | People/places/events in a passage |
| `graph-search` | `graph_enriched_search` | Verse + entities + relationships |
| `ane` | `get_ane_context` | Ancient Near East cultural context (12 dimensions) |
| `similar` | `find_similar_passages` | Semantically similar passages (verify before using!) |
| `tools` | (debug) | List all server tools with full schemas |

## Output flags

- `--pretty / -p` — human-readable Markdown (default is JSON)
- `--raw` — print only the first text block (skip envelope)
- `--url URL` — override the MCP server endpoint

---

## Why not `mavis mcp add study-bible` / `claude mcp add study-bible` / `codex mcp add study-bible`?

Those commands register the MCP server as a permanent, always-on process — the opposite of "just run a script when I need it." This skill is for users who want on-demand access to scholarly Bible data without leaving a long-lived process or registered endpoint behind.

If you actually want a registered MCP, the canonical recipe (from the upstream README) is:

```bash
mavis mcp add study-bible https://studybible-mcp.fly.dev/sse
claude mcp add study-bible https://studybible-mcp.fly.dev/sse
```

…but you lose the script-form CLI this skill provides.

---

## File layout

```
studybible-mcp-skill/
├── SKILL.md                    # agent-facing instructions (YAML frontmatter + Markdown)
├── README.md                   # this file
├── LICENSE                     # MIT
├── _meta.json                  # skill metadata
├── scripts/
│   ├── studybible              # main CLI dispatcher (chmod +x)
│   └── lib/
│       └── mcp_client.py       # MCP-over-SSE client wrapper
└── references/
    ├── tools.md                # full tool reference with all args
    └── hermeneutics.md         # Fee & Stuart genre guardrails
```

---

## License

This skill scaffolding is MIT licensed.

```
MIT License

Copyright (c) 2026 Karl Kenneth Alibuas — OpenLumin

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

The underlying data inherits the upstream licenses:

- **STEPBible** (Greek/Hebrew texts + brief lexicons): CC BY 4.0
- **Liddell-Scott-Jones** (LSJ): public domain
- **Brown-Driver-Briggs** (BDB): public domain
- **Abbott-Smith**: public domain
- **BibleAquifer** (Study Notes, Dictionary, Translation Notes, Key Terms): CC BY-SA 4.0
- **ACAI**: CC BY-SA 4.0

## Credits

Built by **Karl Kenneth Alibuas** at [OpenLumin](https://github.com/kalib-code).

Data courtesy of Tyndale House Cambridge (STEPBible), the public-domain BDB and Abbott-Smith lexicons, BibleAquifer, ACAI, Theographic, and the maintainers of [djayatillake/studybible-mcp](https://github.com/djayatillake/studybible-mcp). Hermeneutical framework per Fee & Stuart, *How to Read the Bible for All Its Worth*.