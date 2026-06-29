---
name: studybible
author: Karl Kenneth Alibuas · OpenLumin (kalib-code)
description: |
  Bible study CLI backed by the Study Bible MCP server (https://studybible-mcp.fly.dev).
  18 scholarly tools: original-language word studies (LSJ Greek, BDB Hebrew, Abbott-Smith),
  morphologically-tagged verses, cross-references (Harrison curated + Treasury of Scripture
  Knowledge), Theographic genealogy graphs, Aquifer study notes, Tyndale Bible Dictionary,
  FIA key theological terms, Ancient Near East cultural context, and Fee & Stuart
  hermeneutics. Triggers on: "look up [verse]", "what does [Greek/Hebrew word] mean",
  "study the word [word]", "cross-references for [verse]", "what does the Bible say about
  [topic]", "who was [biblical person]", "family tree of [person]", "what happened in
  [person]'s life", "history of [place]", "how are [person1] and [person2] related",
  "study notes on [verse]", "what's the cultural context of [verse]", "find passages
  similar to [verse]", "parse [morphology code]". Do NOT use for general devotional
  reading where no lookup is needed, simple Bible trivia the assistant already knows, or
  non-Bible questions — answer those directly instead.

  ## Invocation
  The CLI lives at `~/.mavis/skills/studybible/scripts/studybible` and runs via
  `uv run --with mcp ~/.mavis/skills/studybible/scripts/studybible <cmd> [args]`.
  The first invocation installs `mcp` into a uv-managed cache; subsequent calls reuse it.
  No `mavis mcp add` registration — each call opens a fresh SSE session to the remote.

  ## Output handling
  Output is JSON by default. Pass `--pretty` for Markdown rendering, `--raw` for the
  first text block only. When displaying results to the user, ALWAYS:
  - Show the original Greek/Hebrew text when present (e.g. "Greek: οὕτως γὰρ ἠγάπησεν...")
  - Include the transliteration and Strong's number (e.g. "ἠγάπησεν (ēgapēsen, G25)")
  - Render Mermaid diagrams for genealogy, person-events, place, connection tools
  - Distinguish original-language data (Strong's, morphology, ANE) from secondary content
---

# Study Bible Skill

A Mavis skill wrapper around [djayatillake/studybible-mcp](https://github.com/djayatillake/studybible-mcp), exposed as 18 CLI subcommands instead of an MCP-registered server. Each invocation opens a fresh SSE session to the remote Fly.io endpoint and tears it down — no long-lived process, no `mavis mcp add`, no local DB.

## When to invoke

**Trigger the skill for ANY of the following** — even if you think you know the answer from training. The MCP data is grounded in actual scholarly sources (LSJ, BDB, Abbott-Smith, Aquifer, Tyndale, FIA) and is more reliable than recalled text:

| User intent | Subcommand |
|---|---|
| "Look up John 3:16" / "what does [verse] say" | `verse` |
| "What does [verse] say in Greek/Hebrew?" | `verse` (default includes original) |
| "What does 'agape' / 'hesed' / [Greek/Hebrew word] mean?" | `word` with `STRONGS` (e.g. `G26`) |
| "What's the Greek for [English concept]?" | `search` |
| "What other passages talk about [theme]?" | `refs --theme ...` or `refs --reference ...` |
| "Who was [biblical person]?" | `name` |
| "Show me [person]'s family tree" | `genealogy` |
| "What events happened in [person]'s life?" | `person-events` |
| "Tell me about [place]" / "What happened at [place]?" | `place` |
| "How are [person1] and [person2] related?" | `connection` |
| "Who is in [passage]?" | `people` |
| "What do the study notes say about [verse]?" | `notes` |
| "Look up [topic] in the Bible dictionary" | `dictionary` |
| "Define [theological term]" | `key-term` |
| "What's the cultural context of [verse]?" | `ane` |
| "Find passages similar to [verse]" | `similar` |
| "Parse [morphology code] (e.g. V-AAI-3S)" | `morphology` |
| "Where else does [Strong's number] appear?" | `strongs` |
| "Everything about [verse] in one shot" | `graph-search` |

## Invocation pattern

The canonical script lives at `~/.mavis/skills/studybible/scripts/studybible`. The skill is symlinked into all three agent environments:

| Agent | Skill loaded from | Same script resolves to |
|---|---|---|
| Mavis | `~/.mavis/skills/studybible/` | canonical path |
| Claude Code | `~/.claude/skills/studybible/` (symlink) | canonical path |
| Codex | `~/.codex/skills/studybible/` (symlink) | canonical path |

Always invoke via `uv run --with mcp` so the `mcp` Python package is auto-installed on first run (no manual setup, no global pip install):

```
uv run --with mcp <SCRIPT> <subcommand> [args] [--pretty]
```

Where `<SCRIPT>` is whichever path your environment expects:
- From Mavis / generic shell: `~/.mavis/skills/studybible/scripts/studybible`
- From Claude Code: `~/.claude/skills/studybible/scripts/studybible` (resolves through symlink)
- From Codex: `~/.codex/skills/studybible/scripts/studybible` (resolves through symlink)

Examples:
```
uv run --with mcp ~/.mavis/skills/studybible/scripts/studybible verse "John 3:16" --pretty
uv run --with mcp ~/.claude/skills/studybible/scripts/studybible word G26 --pretty
uv run --with mcp ~/.codex/skills/studybible/scripts/studybible refs "Romans 8:28" --limit 8 --pretty
uv run --with mcp ~/.mavis/skills/studybible/scripts/studybible similar "Daniel 7:7" --limit 5
```

When chaining multiple tools (the common case for a real study question), issue them in parallel — each `uv run` is independent and they all hit the same endpoint. NEVER `mavis mcp add study-bible`, `claude mcp add study-bible`, or any equivalent — that would register the MCP and override this skill's design.

For convenience inside the skill dir there's also `scripts/studybible` — invokable directly if the user's environment has the `mcp` Python package importable (rare on first run; the `uv run --with mcp` form is the safe default).

## Output discipline

When you surface results to the user, follow these rules:

1. **Always show the original language** when `verse`, `word`, or `morphology` returns it. This is what makes the response scholarly:
   > **Romans 5:8** — "But God demonstrates his own love..."
   > Greek: συνίστημι δὲ ... | Key term: συνίστημι (synistēmi, G4921) — "to commend, demonstrate"

2. **Always include the Strong's number** alongside any Greek/Hebrew word. Numbers (G26, H2617) let the reader follow the trail into the lexicons themselves.

3. **Render Mermaid diagrams** for `genealogy`, `person-events`, `place`, `connection`. The server returns a `mermaid` block in the text — surface it verbatim in a fenced ```mermaid block.

4. **Distinguish tier strength** for `refs`. The default limit is 8 but the server suppresses tier-1 (low-vote TSK noise) when the verse is signal-rich. Tell the user when a verse is "not strongly cross-referenced in the topical index" — that's a real hermeneutical observation, not a failure.

5. **Hermeneutics-first, application-second.** Per Fee & Stuart, always work the EXEGESIS sequence before any application:

   1. IDENTIFY — what text(s) are relevant? (often via `refs --reference ...` or `similar ...`)
   2. GENRE — what type of literature? (epistle, narrative, gospel, parable, prophet, psalm, wisdom, apocalyptic — see `references/hermeneutics.md`)
   3. CONTEXT — historical, literary, canonical
   4. CONTENT — what does the text say? (use `verse` with `--morphology` for original languages)
   5. CROSS-REFERENCES — Scripture interprets Scripture (use `refs` or `search`)
   6. APPLICATION — timeless principle behind temporal commands
   7. HUMILITY — acknowledge uncertainty where it exists (e.g. "semantic similarity does not equal theological connection" — warn the user when chaining from `similar`)

6. **Don't allegorize, don't proof-text.** Parables have one or two main points. Narratives describe what happened, not always what to do. Prophets spoke to Israel, not always directly to us. The `references/hermeneutics.md` doc has the genre-specific guardrails.

7. **Verify before publishing.** If a user wants a sermon, study, or report — run at least 3-4 tool calls to ground the answer. Don't answer from training alone.

## Common study chains

- **Word study**: `word STRONGS --pretty` → then `strongs STRONGS --limit 20` to see usage → then `refs --reference <sample verse>` for theological connections.
- **Verse deep-dive**: `verse REF --pretty` → `graph-search REF --pretty` (entities + relationships) → `notes REF` → `refs --reference REF --limit 8`.
- **Passage study**: `people "Romans 8"` → `verse "Romans 8:28" --pretty` → `refs --reference "Romans 8:28"` → `notes "Romans 8"`.
- **Person study**: `name PERSON` → `genealogy PERSON --generations 5` → `person-events PERSON` → `strongs G...` for any key theological word that person used.
- **Place study**: `name PLACE --type place` → `place PLACE --pretty` (renders Mermaid network of events/people).
- **Theme study**: `refs --theme atonement` → pick 2-3 refs from the list → `verse` each one → `word` any key Greek/Hebrew terms.
- **ANE context**: `ane "Genesis 1:1" --dimension cosmology_worldview` (or `--dimension ane_methodology` first, to read the interpretive methodology guardrails).

## Error handling

- If a tool returns `is_error: true`, surface the error message; do NOT silently substitute training recall.
- If the SSE endpoint is unreachable, the CLI exits with code 1 and prints `error: <message>` to stderr. Tell the user the remote is unreachable and offer to fall back to a different approach.
- If a verse is not in the DB, the server returns a "not found" message — don't fabricate. Suggest trying `search` with a key word instead.

## What this skill is NOT

- It does NOT replace careful, slow Bible reading. Tools augment reading; they don't substitute for it.
- It does NOT provide theological conclusions. The hermeneutical framework is a guardrail for sound reading, not a system for deriving doctrine.
- It does NOT register an MCP server. The whole point of the skill form is to use these tools on demand without leaving a long-lived process or registered endpoint behind. Don't `mavis mcp add study-bible`.

## File map

- `scripts/studybible` — main CLI dispatcher (Python 3.10+, requires `mcp` package)
- `scripts/lib/mcp_client.py` — MCP-over-SSE client wrapper
- `references/tools.md` — full tool reference (all 18 subcommands with parameter docs)
- `references/hermeneutics.md` — Fee & Stuart genre-specific interpretation guardrails
- `README.md` — quick human reference