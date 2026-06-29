# Tools Reference — 18 Subcommands

All 18 MCP tools, mapped 1:1 to CLI subcommands. Output is JSON by default; add `--pretty` for human-readable Markdown, `--raw` for the first text block only.

Invocation:
```
uv run --with mcp ~/.mavis/skills/studybible/scripts/studybible <subcommand> [args] [--pretty]
```

---

## 1. `verse` → `lookup_verse`

Retrieve a verse with English translation, original Greek/Hebrew text, word-by-word breakdown, Strong's numbers, morphological parsing, and genre-specific interpretation guidance.

```
studybible verse "John 3:16"
studybible verse "Romans 8:28" --morphology
studybible verse "Gen 1:1" --no-original
```

Arguments:
- `reference` (required) — `"John 3:16"`, `"Gen 1:1"`, `"Romans 3:21-26"`
- `--no-original` — skip Greek/Hebrew text
- `--morphology` — include grammatical parsing for each word

---

## 2. `word` → `word_study`

Deep dive into a Greek or Hebrew word. Greek entries include both LSJ (classical breadth) and Abbott-Smith (NT-focused, with LXX/Hebrew equivalents, synonym discussions, NT occurrence counts). Hebrew entries include full BDB.

```
studybible word G26            # agapē
studybible word H2617          # hesed
studybible word love --lang greek
```

Arguments:
- `STRONGS` (positional) — Strong's number, e.g. `G26`, `H3068`
- `WORD` (positional) — English word to look up (alternative to Strong's)
- `--language / --lang` — `greek` | `hebrew` (only used with WORD)

Returns: original script, transliteration, Strong's number, brief definition, full LSJ/BDB entry, Abbott-Smith (Greek only), LXX/Hebrew cross-refs, NT usage count, related words, example passages.

---

## 3. `search` → `search_lexicon`

Search lexicons by English meaning. Find all Greek/Hebrew words that translate a concept.

```
studybible search love
studybible search faith --lang greek --limit 5
```

Arguments:
- `query` (required) — English word, transliteration, or concept
- `--language / --lang` — restrict to one language
- `--limit` — max results (default 10)

---

## 4. `refs` → `get_cross_references`

Two complementary modes:
- **By verse reference** — passages historically read alongside a given verse (4 datasets, tier-ranked: Harrison curated, Gage typology, Burnett argued chain, Treasury of Scripture Knowledge)
- **By theme** — hand-curated chains for major doctrines

```
studybible refs --reference "John 3:16"
studybible refs --theme atonement
studybible refs --reference "Romans 8:28" --source ch --limit 20
studybible refs --reference "Heb 10:5" --min-strength 0   # exhaust long-tail
```

Arguments:
- `--reference` — Bible reference (or...)
- `--theme` — one of: `salvation_by_grace`, `deity_of_christ`, `atonement`, `resurrection`, `holy_spirit`, `justification`
- `--source` — restrict to one dataset: `ch` | `tsk` | `gage` | `burnett`
- `--limit` — cap on rows (default 8, raise to 20-30 for exhaustive study)
- `--min-strength` — TSK vote floor; setting this disables tier-1 suppression

**Tier rules** — by default the server suppresses low-vote TSK noise when the verse has ≥3 strong refs. So:
- Signal-rich verses return 6-8 strong refs spanning curated + consensus-TSK
- Signal-poor verses return fewer rows — that's correct, not a bug
- To get the long tail: pass `--source tsk` OR `--min-strength 0`

**Reading the output**: each row carries `type` (dataset), `relevance` (native strength), and sometimes `tsk_votes`. TSK vote counts: ≥500 = extraordinary (top 0.01%), 100-499 = very strong, 50-99 = strong, 20-49 = solid, 10-19 = moderate, 5-9 = weak, <5 = noise.

---

## 5. `name` → `lookup_name`

Information about a biblical person, place, or thing, enriched with ACAI entity annotations (variant names, roles, verse reference counts, attributed speeches).

```
studybible name Abraham
studybible name David --type person
studybible name Jerusalem --type place
```

Arguments:
- `NAME` (required) — name to look up
- `--type` — `person` | `place` | `thing`

Returns: original Hebrew/Greek form, type, description, key references, family relationships, ACAI annotations.

---

## 6. `morphology` → `parse_morphology`

Explain a Greek or Hebrew morphology code.

```
studybible morphology V-AAI-3S
studybible morphology N-GSF --lang greek
studybible morphology Vqp3ms --lang hebrew   # Hebrew Westminster code
```

Arguments:
- `code` (required) — e.g. `V-AAI-3S` (Greek), `Vqp3ms` (Hebrew)
- `--language / --lang` — `greek` (default) | `hebrew`

Returns: part of speech, person, number, tense, voice, mood, case, gender.

---

## 7. `strongs` → `search_by_strongs`

Find all verses containing a specific Strong's number. Use after `word` to see actual usage.

```
studybible strongs G26 --limit 20
studybible strongs H2617 --limit 50
```

Arguments:
- `STRONGS` (required) — `G26` or `H430`
- `--limit` — max verses (default 20)

---

## 8. `notes` → `get_study_notes`

Scholarly study notes + translation notes from three sources: Aquifer Open Study Notes, unfoldingWord Translation Notes, SIL Translator Notes.

```
studybible notes "John 3:16"
studybible notes "Genesis 1" --chapter-only
```

Arguments:
- `reference` (required) — Bible reference (verse or chapter)
- `--chapter-only` — return all notes for the chapter

---

## 9. `dictionary` → `get_bible_dictionary`

Look up a topic in the Tyndale Bible Dictionary (500+ articles: people, places, theology, history, archaeology).

```
studybible dictionary "Pharisees"
studybible dictionary "covenant"
studybible dictionary "baptism"
```

Arguments:
- `TOPIC` (required) — topic to look up

---

## 10. `key-term` → `get_key_terms`

Look up a key theological term in the FIA Key Terms database (200+ terms with biblical usage and translation guidance).

```
studybible key-term atonement
studybible key-term agape
studybible key-term justification
```

Arguments:
- `TERM` (required)

---

## 11. `genealogy` → `explore_genealogy`

Trace family relationships for a biblical person using Theographic genealogical data (1,100+ persons).

```
studybible genealogy David --generations 5
studybible genealogy Abraham --direction ancestors --generations 10
studybible genealogy Ruth --direction both
```

Arguments:
- `PERSON` (required)
- `--direction` — `ancestors` | `descendants` | `both`
- `--generations` — max generations to trace (default 5)

Returns: family tree with generation numbers, relationship types, **Mermaid diagram** — surface the Mermaid block in your response.

---

## 12. `person-events` → `explore_person_events`

Timeline of every event in a person's biblical life, with locations and approximate dates.

```
studybible person-events Moses
studybible person-events Paul
```

Arguments:
- `PERSON` (required)

Returns: chronological event list with locations, **Mermaid timeline diagram**.

---

## 13. `place` → `explore_place`

Complete biblical history of a location: events, people born/died there, geographic data.

```
studybible place Jerusalem
studybible place Bethlehem
studybible place Sinai
```

Arguments:
- `PLACE` (required)

Returns: events, people, coordinates, **Mermaid network diagram**.

---

## 14. `connection` → `find_connection`

Find the shortest family relationship path between two biblical people.

```
studybible connection Ruth Jesus
studybible connection Abraham Moses
```

Arguments:
- `PERSON1` (required)
- `PERSON2` (required)

Returns: relationship path, **Mermaid flowchart**.

---

## 15. `people` → `people_in_passage`

All people, places, and events mentioned in a chapter or verse.

```
studybible people "Romans 8"
studybible people "Genesis 22:1"
```

Arguments:
- `reference` (required) — chapter (`"Romans 8"`) or verse (`"Genesis 22:1"`)

---

## 16. `graph-search` → `graph_enriched_search`

Verse text + all entities mentioned + family relationships for each person. The most comprehensive single-query view of a verse.

```
studybible graph-search "Genesis 22:1"
studybible graph-search "Matthew 1:1"
```

Arguments:
- `reference` (required) — must be a verse, not a chapter

---

## 17. `ane` → `get_ane_context`

Ancient Near East cultural and historical context. 12 dimensions × 9 periods. Essential for passages where modern Western assumptions might obscure the original meaning.

```
studybible ane "Genesis 1:1"                          # all relevant ANE for the passage
studybible ane "Genesis 15:1" --dimension legal_covenant
studybible ane --dimension cosmology_worldview --period patriarchal
studybible ane --dimension ane_methodology            # read this first for guardrails
```

Arguments:
- `REFERENCE` (optional) — Bible reference
- `--dimension` — one of: `cosmology_worldview`, `religious_practices`, `social_structure`, `legal_covenant`, `political_imperial`, `economic_life`, `literary_conventions`, `warfare_military`, `daily_life_material_culture`, `death_afterlife`, `gender_family`, `education_literacy`, `ane_methodology`
- `--period` — `patriarchal` | `exodus_conquest` | `judges_early_monarchy` | `united_monarchy` | `divided_monarchy` | `assyrian_babylonian` | `persian` | `hellenistic` | `roman`
- `--detail` — `brief` | `standard` (default) | `full`

---

## 18. `similar` → `find_similar_passages`

Find semantically similar passages using vector embeddings. **WARNING: semantic similarity does NOT equal theological connection** — verify with `verse` before drawing any conclusion.

```
studybible similar "Daniel 7:7" --limit 5
studybible similar "John 3:16" --limit 10
```

Arguments:
- `reference` (required)
- `--limit` — default 10

---

## Debug: `tools`

Lists every tool exposed by the remote server with full descriptions and input schemas.

```
studybible tools --pretty
```