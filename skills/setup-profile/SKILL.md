---
name: setup-profile
description: Build or update the author's voice profile by reading their past articles (a blog platform export, saved HTML/markdown files, or pasted text). Use when the user wants to set up, create, refresh, or edit their writing style or voice profile before writing articles.
---

# Setup Profile

Build a voice profile that describes how this author writes, from their own published articles. The `write-article` skill loads it every time it drafts, so accuracy matters more than speed. Every claim in the profile must come from evidence in the articles or from the author.

Talk to the author in plain conversation. When this skill says "ask", ask one question, then wait for the answer before continuing.

## Step 1: Decide where the profile lives

- If a `.byline/` folder exists in the current working directory, use `.byline/profile.md` (a per-project profile).
- Otherwise use `~/.byline/profile.md` (the author's global profile).

Tell the author which path you will use. If a profile already exists there, read it now: you'll compare against it in Step 7.

## Step 2: Collect the articles

If the user named a folder or files when invoking this skill, use those. Otherwise ask where the articles are. Accept any of:

- **A folder** of `.md`, `.html`, or `.txt` files (one article per file).
- **A blog platform export** (most platforms offer a "download your data" archive). Extract it and use the post files. Skip unpublished drafts; exports usually mark them, for example with a `draft_` filename prefix or a draft status field.
- **Individual files**, or **text pasted into the chat**.
- **Article URLs:** try them, but warn that many platforms block automated reading and suggest an export instead.

Read every article. Then list what you found as a short table (title, publish date if known, approximate word count) and ask the author to confirm the list, and whether any of these should be left out (for example co-written posts or guest posts).

- **Fewer than 3 articles:** explain that a profile from so little text will mostly guess, and continue only if the author agrees. Mark the profile "low confidence" in its Voice Summary.
- **More than 30:** use the 30 most recent, and say so.

## Step 3: Strip what the author didn't write

Ignore everything that isn't the author's own prose before analysing:

- Platform chrome: tag links, bylines, avatars, read time, "Member-only story", clap/listen/share/follow buttons, "Written by…" boxes, follower counts, responses, "More from…" lists.
- Publication promos appended to posts, such as "Thank you for being a part of the community…", newsletter sign-ups, and social links belonging to the publication.
- Tracking parameters in links (`?source=…`).
- Image captions that only credit a photo source ("Photo by X on Unsplash"). Keep the fact that the author credits images, but don't analyse the caption as prose.

Code blocks are the author's choice of what to show, but they are not prose. Count them for Structure; exclude them from Rhythm and Vocabulary.

## Step 4: Analyse each article

For each article, note briefly: publish date, length, how it opens, how it's structured, how it closes, the tone, recurring phrases, and anything distinctive. You need these notes for Steps 5 and 6; they don't go into the profile.

## Step 5: Find the modes and weight recent writing

- **Group the articles into modes:** sets of posts that clearly differ in purpose, length, structure, or tone (for example "multi-part deep-dive series" vs. "short how-to tip"). Most authors have 1–3. Don't invent modes the evidence doesn't support; a single mode is a fine answer.
- **Weight recent writing most heavily.** Voices change. The Voice Summary, Rhythm, and Do/Don't rules describe how the author writes now: give the most recent third of the articles roughly double the influence of the rest.
- **Keep earlier styles separate.** If older posts read clearly differently, record them as their own mode marked "earlier" rather than averaging them into the current voice. Averaging two styles produces a voice that matches neither.

## Step 6: Draft the profile

Fill in `profile-template.md` (in this skill's folder) section by section. Replace every bracketed guidance text.

- **Be concrete.** Quote real phrases. Measure rhythm roughly (average sentence length, paragraph length) rather than describing it with adjectives.
  - Good: "Opens with a situation the reader recognises ('Remember you putting some console logs in your live web application…'), then promises the fix in the second paragraph."
  - Bad: "Engaging, reader-friendly introductions."
- **Make Do/Don't rules checkable** against a draft, and cite the evidence for each.
- **Never Uses:** only list generic-AI words and phrases that are genuinely absent from the samples and that clash with this author's register.
- **Exemplars:** pick 3–5 verbatim passages, each at most ~80 words, mostly from recent posts, with at least one per current mode. Copy them exactly, including the author's punctuation and curly quotes (’ “ ”); don't normalise them to straight quotes.
- **Keep it under ~250 lines.** It is loaded for every article.

## Step 7: Review with the author

Before saving, show the author:

1. The Voice Summary.
2. The modes you found, with their eras and example titles.
3. The five most important Do/Don't rules.

Then ask, one at a time:

1. "Does this sound like you? What's wrong or missing?"
2. "Is there anything in your older posts you no longer want to sound like?"
3. "Are there habits in your writing I should **not** copy, such as typos, grammar slips, or phrases you've gone off?" (Mention any you noticed, as neutral observations.)

Fold each answer in. Record the answers under **Keep vs. Don't Copy** and **Author Corrections** (dated). Author corrections override what the articles suggest.

## Step 8: Save

- **No existing profile:** create the folder if needed and write the file.
- **A profile already exists:** summarise what changed (sections added, rules changed, modes changed), then ask before overwriting. If the author agrees, first save the old one alongside it as `profile.previous.md`.

Finish by telling the author:

- the path of the profile, and that it's plain markdown they can edit any time;
- that the next step is `write-article` with a topic.

## Rules

- Use only the author's own articles and answers as evidence. Don't add traits because they're common among technical writers.
- Don't send the articles or the profile anywhere except reading and writing the local files.
- If something in the samples is ambiguous (for example one post that is very different), ask the author rather than guessing.
