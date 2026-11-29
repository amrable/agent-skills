---
name: illustrator
description: Explains a topic or a part of the code as a plain local HTML page with D2 diagrams and a jargon appendix, for a visual learner. Use when the user asks to explain, illustrate, walk through or help them understand a topic, a flow, a module, a function or how something works, or says "illustrate" / "/illustrator".
---

# Illustrator

The user is a visual learner. They want to *see* how a thing works, then read short text that
labels what they see. Output is one local HTML page — never a claude.ai Artifact, never a long
chat answer.

`$SKILL` below is this skill's directory.

## Output

Write into the current project (or `~/illustrator/` when there is no project):

```
docs/illustrator/<slug>.html          built page — the only file the user opens
docs/illustrator/<slug>/
  page.html                           source page with <!-- d2:NAME --> markers
  diagrams/NAME.d2                    one file per diagram
```

`<slug>` is the topic in kebab case, e.g. `push-batching`.

## Steps

1. **Scope.** Pin down what is being explained. If the request is vague ("explain pushes"),
   pick the most likely meaning from the code and say so in one line; ask only when two readings
   lead to very different pages.
2. **Read the real thing.** Read the code, configs, READMEs, schema. Every claim and every box
   in a diagram must come from something you read. Note `file:line` for the key spots.
3. **Plan the pictures first.** Decide 2–5 diagrams before writing prose. Good picks:
   - big picture: where this piece sits among services / packages / stores
   - flow: what happens step by step, request or data moving through (sequence diagram when
     order and actors matter)
   - structure: types, tables, or modules and how they relate
   - states: lifecycle of a thing, when it has states
   - before/after: when explaining a change
4. **Write `page.html`** using the template below.
5. **Build and open:**
   ```
   python3 $SKILL/scripts/build.py docs/illustrator/<slug>
   open docs/illustrator/<slug>.html
   ```
   Fix any D2 error it reports and rerun.
6. In chat, reply with the path and 2–3 lines on what the page covers. Nothing more.

## Page shape

Order, top to bottom:

1. **One-line answer** — what this is, in one plain sentence.
2. **Big picture** — first diagram, then 2–4 sentences.
3. **How it works** — the main flow, as a diagram plus numbered steps that match the diagram's
   labels (step 1 in text = arrow `1` in the diagram).
4. **Deeper sections** — one `<h2>` per sub-topic, each led by its diagram or a small table.
   Short code excerpts (≤ 15 lines) only where the exact code matters, with `file:line`.
5. **Gotchas** — surprising behaviour, edge cases, things that bite. Skip if none.
6. **Where to look** — list of `file:line` links to the key code.
7. **Appendix: Jargon** — always present. See below.

## Writing rules

- Short, simple English. Short sentences. No filler, no "In this document we will…".
- Picture first, text second. A section without a visual should be rare.
- Text labels the picture; it does not repeat it.
- Every jargon term (domain words like "venv", "jsonset", tech words like "fan-out",
  "idempotent", acronyms like "APNs", "FCM", "SQS") is linked on first use:
  `<a href="#j-apns">APNs</a>`, and gets an entry in the appendix.
- Use real names from the code (function, table, queue names) in `<code>`.

## Jargon appendix

Last section, `<h2 id="jargon">Appendix: Jargon</h2>`, as a `<dl>`, alphabetical:

```html
<dt id="j-apns">APNs</dt>
<dd>Apple Push Notification service — Apple's server that delivers pushes to iPhones.
    Here: <code>pusher</code> sends iOS pushes to it.</dd>
```

Each entry: what it means in general (one sentence, plain words, no new jargon) + what it means
*in this codebase* when that differs or matters. Include every term a newcomer to this exact
codebase would stumble on, not only textbook terms.

## D2 diagrams

- One file per diagram in `diagrams/NAME.d2`; place it in the page as
  `<figure><!-- d2:NAME --><figcaption>What this shows</figcaption></figure>`.
- Keep it readable: ≤ 12 boxes. Split rather than cram.
- Label every arrow with what moves (`"device token"`, `"HTTP POST /push"`), and number the
  arrows in flow diagrams (`"1. enqueue"`).
- Use shapes for meaning: `shape: cylinder` stores, `shape: queue` queues, `shape: person` users,
  `shape: cloud` external services, containers (`a: { ... }`) for service/package boundaries.
- Sequence diagrams: `shape: sequence_diagram` at the top level.
- Highlight the part being explained, dim the context:
  `style.fill: "#fff3c4"` for focus, `style.opacity: 0.5` for context.
- Check D2 syntax with `d2 fmt diagrams/NAME.d2` if unsure; the build reports errors with line
  numbers.

## HTML template

No CSS frameworks, no colours, no theming — only readable type. Copy this skeleton:

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>TOPIC</title>
<style>
  body { font: 18px/1.6 -apple-system, "Segoe UI", Helvetica, Arial, sans-serif;
         max-width: 860px; margin: 2rem auto; padding: 0 1rem; }
  code, pre { font: 15px/1.5 ui-monospace, Menlo, monospace; }
  pre { overflow-x: auto; }
  figure { margin: 1.5rem 0; }
  figure svg { max-width: 100%; height: auto; }
  dt { font-weight: bold; margin-top: 1rem; }
</style>
</head>
<body>
<h1>TOPIC</h1>
<p><strong>In one line:</strong> …</p>
<nav>…links to each h2…</nav>
…
<h2 id="jargon">Appendix: Jargon</h2>
<dl>…</dl>
</body>
</html>
```
