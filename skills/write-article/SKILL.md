---
name: write-article
description: Interview the author about a topic and write a paste-ready HTML blog draft in their own voice, using their saved voice profile. Use when the user wants to write, draft, or start a blog post or article.
---

# Write Article

Turn the author's knowledge into a blog draft that sounds like them. The substance comes from the author, gathered in a short interview. The voice comes from their profile. You supply structure and prose, and never invent the author's experiences.

Talk to the author in plain conversation. When this skill says "ask", ask one question, then wait for the answer before continuing.

Files in this skill's folder:
- `article-template.html`: the output skeleton
- `formatting.md`: which HTML survives pasting into a blog editor
- `style-checklist.md`: the self-review list

## Step 1: Load the profile

- If a `.byline/` folder exists in the current working directory, read `.byline/profile.md`.
- Otherwise read `~/.byline/profile.md`.

If there's no profile, **stop**. Tell the author to run the `setup-profile` skill first. Don't fall back to a generic voice.

Read the whole profile. **Author Corrections** override everything else in it. Modes marked retired are never used.

## Step 2: Get the topic

Use the topic the author gave when invoking this skill. If there isn't one, ask: "What do you want to write about?"

## Step 3: Interview for the substance

Ask one question at a time, usually 4–8 in total. Each question goes after something only the author knows. Where it helps, attach your best guess so the author can react instead of starting from scratch.

Cover these, skipping any the author has already answered:

1. **The trigger:** what happened that makes this worth writing about (a problem they hit, a project, a course, a decision)?
2. **The reader:** who is it for, and what should they be able to do or understand afterwards? Also: is it a quick tip, a tutorial, a deep dive, or part of a series?
3. **The specifics:** what they tried, what broke, the exact error, the commands or code, versions, numbers.
4. **The verdict:** their opinion. What worked, what they'd avoid, and when this approach is the wrong choice.
5. **The story bits:** a moment, an analogy, or a joke they'd tell a colleague about this. The profile says whether humour and analogy are part of the voice.

- Good question: "What broke first when you moved the build to Fastlane, and how did you notice?"
- Bad question: "Can you tell me more about your experience?"

Keep a running **fact sheet** of everything the author tells you: claims, numbers, code, opinions, anecdotes. The draft may only state author-specific facts that are on this sheet.

If the author pastes code, logs, or notes, read them and ask only about the gaps. If they say "enough" or "just write it", stop and go to Step 4.

**Check claims against the source.** When the author points to a file, notebook, repo, or folder as the source of a claim ("it was in my capstone", "see this notebook"), read it if you can, and put on the fact sheet only what it actually shows. If it contradicts what the author said, or your own guess, tell them what you found and ask which is right; don't pick one quietly. Treat your own guesses in questions the same way: a guess is not a fact until the author or the source confirms it. If you can't read the file, say so and keep the claim as the author stated it.

## Step 4: Propose the outline

Show the author:

- **Angle:** one sentence on what the article argues or teaches.
- **Mode:** which profile mode it follows, and why.
- **Working title:** in the author's title style (see the profile's Structure section).
- **Target length:** choose it for this topic and reader. A narrow tip might be ~600 words; a tutorial with setup and code ~1,200–1,800; a deep dive ~2,000–2,500. Use the profile's typical range for the mode as a reference, not a default, and say in one line why this length fits.
- **Sections:** each heading with a one-line note on what goes in it and which fact-sheet items it uses.
- **Gaps:** anything the article needs that the author hasn't supplied. These become `[TODO: …]` markers unless the author fills them now.

Ask the author to approve or change it. Don't draft until they approve. Apply any changes, including to the length.

## Step 5: Draft

Write the article in the author's voice:

- **Follow the profile.** Use its Do/Don't rules, its rhythm, its opening and closing patterns for the chosen mode, and its signature phrases where they fit naturally (don't force them all in). Follow **Keep vs. Don't Copy**: reproduce the author's style, not their slips.
- **Exemplars are a reference for sound, not material.** Never copy their sentences into the new article.
- **Facts:** author-specific claims (what they did, saw, measured, or think) come only from the fact sheet. Well-established general technical knowledge is fine. Anything else the article needs (a number, a version, a link, a quote, a screenshot) becomes a visible `[TODO: …]` marker that says exactly what's missing, for example `[TODO: add the build time before and after Fastlane]`. Never fill a gap with a plausible-sounding invention.
- **Code:** use the author's code as given; only fix obvious typos and tell them you did. Short, generic illustrative snippets are fine when clearly generic. If the author mentioned code they didn't paste, use a `[TODO: paste …]` marker.
- **Images:** include an image only if the author gave its URL. Otherwise, where a screenshot would help, add `[TODO: screenshot of …]`. Never invent image URLs.
- **Length:** aim for the approved target, within about 15%. You can't judge length by eye, so measure it (Step 8) rather than estimating.

## Step 6: Self-review

Check the draft against `style-checklist.md` and the profile's Do/Don't list. Revise it. Keep a short list of what you changed; you'll report it in Step 9.

## Step 7: Metadata

Prepare everything the template's metadata block needs:

- **Display title:** final title, in the author's style.
- **Subtitle:** one sentence. Many editors drop a pasted subtitle, so it goes in the metadata only; the author adds it in their post settings.
- **SEO title:** at most 60 characters. Count them. Make it more search-friendly than the display title if needed.
- **SEO description:** 140–156 characters. Count them.
- **Topics:** up to 5 topics (tags), drawn from the article and the profile's Usual Subjects.
- **Cover image:** 2–3 short search phrases for free stock photos that fit the article's theme, plus alt text for the eventual cover. Build each link by URL-encoding the phrase (spaces become `%20`):
  - `https://unsplash.com/s/photos/<phrase>`
  - `https://www.pexels.com/search/<phrase>/`
  - `https://pixabay.com/images/search/<phrase>/`
- **Draft notes:** word count, the number of `[TODO]` markers, and any image captions the author should type in after pasting (pasted captions are often dropped).

## Step 8: Write the HTML file

Fill `article-template.html` exactly as it is laid out:

- Replace every `{{PLACEHOLDER}}`. Repeat the topic `<li>` once per topic and the cover-phrase `<li>` once per phrase. Put the body after the `<h1>`; there's no subtitle paragraph in the body. For `{{CAPTIONS}}`, write ` · Image captions to add after pasting: (1) "…"` or nothing if there are no images.
- The body follows `formatting.md`: only the allowed tags and attributes, no `figcaption`, one level of lists, `<pre><code>` for code with `<`, `>` and `&` escaped, and absolute `https://` links.
- The display title in the metadata must equal the `<h1>` text exactly.

Save it to `articles/<YYYY-MM-DD>-<slug>.html` in the current working directory, using today's date and a short slug from the title. Create `articles/` if needed. If the file already exists, ask before overwriting.

**Measure, then check.** Word counts must be measured, never estimated:

1. Count the words in the article body. If you can run Python, this plugin's checker (two folders up from this skill) reports it: `python3 <plugin root>/scripts/check_article.py <file>`. Otherwise use any word-count tool on the body text.
2. If the count is more than ~15% over or under the approved target, revise the draft (cut from general material first, never from the author's own story) and measure again.
3. Put the measured number in the Draft notes.
4. Run the checker and fix anything it reports.

If you have no way to run any tool, write `~N words (estimated, not measured)` in the Draft notes and tell the author.

## Step 9: Report

Tell the author:

- the file path, the word count, and the number of `[TODO]` markers (list them);
- what the self-review changed, in a few bullets;
- how to publish: open the file in a browser, select from the title to the end of the article, paste it into a new post in their blog editor, resolve the TODOs, then set the subtitle, topics, SEO title and description, and the cover image from the yellow box.

## Rules

- One interview question per message.
- Never invent the author's experiences, numbers, quotes, or opinions. Use `[TODO: …]` instead.
- Never publish anything or send the author's material anywhere. This skill only writes the local HTML file.
- Don't download or hotlink images the author didn't provide.
