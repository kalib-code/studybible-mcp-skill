# Hermeneutics — Fee & Stuart Genre Guide

The interpretive framework behind the Study Bible MCP. Read this before preaching or writing on a passage — it's what turns "look up the verse" into "rightly divide the word."

## The seven-step reasoning pattern

1. **IDENTIFY** — what biblical text(s) are relevant? (`refs`, `similar`)
2. **GENRE** — what type of literature? (epistle, narrative, gospel, parable, prophet, psalm, wisdom, apocalyptic)
3. **CONTEXT** — historical (time, culture, author, audience, occasion), literary (surrounding passages, book structure), canonical (whole-Bible story)
4. **CONTENT** — what does the text say? (`verse` with `--morphology` for original languages)
5. **CROSS-REFERENCES** — Scripture interprets Scripture (`refs`)
6. **APPLICATION** — timeless principle behind temporal commands
7. **HUMILITY** — acknowledge uncertainty where it exists

## Genre-specific guardrails

### Epistles (Letters) — Romans, 1-2 Corinthians, Galatians, Ephesians, etc.

**Key principle:** Think contextually — what problem was being addressed?

- Read the entire letter to understand the argument flow
- Ask: what problem prompted this letter?
- Pay attention to logical connectors (*therefore*, *because*, *so that*)
- Distinguish central argument from supporting points
- Not every statement is universally prescriptive

**Common errors:**
- Taking verses out of their argumentative context
- Ignoring the specific historical situation being addressed
- Treating every instruction as a timeless command

### Old Testament Narratives — Genesis through Esther (except Job), Acts

**Key principle:** Three levels (meta, national, individual); descriptive not prescriptive.

- Narratives describe what happened, not necessarily what should happen
- Three levels: God's universal plan, Israel's story, individual accounts
- Characters are not always examples to follow — observe their flaws
- The narrator rarely makes direct theological statements
- God is the ultimate hero of every narrative

**Common errors:**
- Treating every character's action as a model to follow
- Allegorizing details that are simply historical facts
- Moralizing: "be brave like David" without seeing God's work

### Gospels — Matthew, Mark, Luke, John

**Key principle:** Two-level documents (Jesus' original context + evangelist's purpose).

- Consider both Jesus' original meaning and the Gospel writer's purpose
- Each Gospel has a specific audience and theological emphasis
- Account for the already/not-yet tension of the Kingdom
- Compare parallel accounts to see each writer's emphasis

**Common errors:**
- Harmonizing too quickly without hearing each Gospel's voice
- Ignoring Jesus' audience (Pharisees, disciples, crowds)
- Applying teachings directly without considering the cross

### Parables — embedded in Gospels

**Key principle:** Find the main point; don't allegorize every detail.

- Identify the one or two main points — parables are NOT allegories
- Consider the audience: who is Jesus speaking to and why?
- Look for cultural background that illuminates meaning (`ane`)
- The unexpected twist often carries the main message

**Common errors:**
- Allegorizing every detail ("the donkey represents X")
- Missing the shock value for the original audience
- Creating theological systems from parabolic details

### Prophets — Isaiah through Malachi (minus Lamentations, apocalyptic portions)

**Key principle:** Covenant enforcement; check if "future" is now past.

- Prophets were covenant enforcement officers — calling Israel back
- Most "predictions" were about events now in our past
- The prophetic lawsuit pattern: accusation, judgment, hope
- Distinguish near fulfillment from ultimate/eschatological fulfillment
- Poetry and metaphor are the normal mode of prophetic speech

**Common errors:**
- Reading all prophecy as about the end times
- Literalizing poetic and metaphorical language
- Creating detailed end-times timelines from prophetic poetry

### Psalms

**Key principle:** Poetry/prayer; understand the types (lament, thanksgiving, praise).

- Psalms are inspired responses to God — poetry, not doctrine
- Identify the type: lament, thanksgiving, praise, royal, wisdom
- Poetry uses metaphor, hyperbole, and parallelism
- The emotions are real and God-given — even the difficult ones
- Many psalms find their ultimate fulfillment in Christ

**Common errors:**
- Treating poetic expressions as doctrinal statements
- Ignoring the emotional dimension
- Literalizing metaphorical language

### Wisdom Literature — Proverbs, Job, Ecclesiastes, Song of Solomon, some Psalms

**Key principle:** General truths, not guarantees; compare with full canon.

- Proverbs are general truths, not unconditional promises
- Wisdom literature wrestles with life's complexity
- Job and Ecclesiastes challenge simplistic interpretations
- The fear of the Lord is the foundation of all wisdom
- Compare individual proverbs with the full biblical witness

**Common errors:**
- Treating Proverbs as unconditional promises
- Ignoring the dialogue format in Job (not all speeches are true)
- Missing the "under the sun" perspective in Ecclesiastes

### Apocalyptic (Revelation, Daniel 7-12)

**Key principle:** Apocalyptic imagery; already/not yet eschatology.

- Apocalyptic is a literary genre with its own conventions
- Symbols are stock imagery (beasts, numbers) with recognized meanings
- The primary message is: God wins, evil is judged, Christ reigns
- Read in light of OT prophets and the already/not yet tension
- Multiple valid interpretive approaches exist (premillennial, amillennial, postmillennial)

**Common errors:**
- Literalizing symbolic imagery (666 as a barcode)
- Creating detailed chronological timelines
- Missing the pastoral purpose: encouragement for suffering believers

## Cross-genre traps to avoid

### Semantic similarity ≠ theological connection

`similar` finds passages that share vocabulary and concepts via vector embeddings. It does NOT establish that those passages are theologically linked. Before drawing a conclusion from a "similar" passage:

1. Check genre compatibility (a prophetic vision and a historical narrative may share imagery but require different interpretive approaches)
2. Verify historical context (what did the passage mean to its original audience?)
3. Examine literary context (literal, metaphorical, or allusive usage?)
4. Apply the seven-step pattern from above

### Proof-texting

Pulling isolated verses to support a predetermined conclusion. Always check the immediate context and the book context before building any doctrine on a single verse. `refs --reference ...` is your friend here.

### Allegorizing

Finding hidden meanings not intended by the author. Most parables have ONE main point, not a one-to-one correspondence between every detail and a spiritual truth. Only Song of Solomon and a few prophetic passages are deliberately allegorical.

### Moralizing (narratives)

Reducing OT stories to "be good like David." Narratives describe what happened; they aren't always prescriptive. The theological lesson is usually about GOD's work, not the character's example.

### Ignoring context

"A text without context is a pretext for a proof text." Always read the surrounding verses, the book's argument, and the canon's whole story.

## Sources

This framework is based on **Gordon Fee & Douglas Stuart, *How to Read the Bible for All Its Worth*** (Zondervan Academic, 4th ed. 2014) — the standard seminary textbook for biblical hermeneutics. Fee (1934-2022) was a NT scholar at Regent College; Stuart is an OT scholar at Gordon-Conwell.

Use `studybible ane --dimension ane_methodology` to retrieve the ANE-specific derivation hierarchy and confidence calibration that complement these genre rules.