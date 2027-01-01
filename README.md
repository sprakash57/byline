# byline

A Claude Code plugin that helps developers write blog posts **in their own voice, with their own substance**.

- **`setup-profile`** reads your past articles and writes a voice profile in markdown that you can read and edit.
- **`write-article`** interviews you about a topic one question at a time, agrees an outline and a target length with you, drafts the article in your voice, and saves one HTML file that's ready to paste into your blog editor. The file comes with an SEO title, SEO description, topics and free cover-image search links.

It writes from what *you* tell it. Anything it needs but doesn't know, such as a number, a link or a screenshot, shows up as a visible `[TODO: …]` marker instead of a made-up fact.

## Install

You need [Claude Code](https://claude.com/claude-code). Run these two commands in your terminal:

```bash
claude plugin marketplace add sprakash57/byline
claude plugin install byline@byline
```

Check that it loaded: type `/byline:` in Claude Code and both skills should be listed.

## Quick start

### 1. Build your voice profile (once)

Get 5–10 of your past articles as local files. Any of these work:

- Your blogging platform's export (most let you download your posts as HTML).
- Saved `.html`, `.md` or `.txt` files.
- Text pasted straight into the chat.

Article URLs also work on a best-effort basis, because many sites block automated requests.

```
/byline:setup-profile
```

It asks where the articles are, then reads them and drafts the profile:

- **Modes:** your different kinds of post, such as tutorials and deep dives. Recent posts count more.
- **How you write:** your tone, rhythm, structure and vocabulary.
- **Do / Don't rules.**
- **Exemplars:** short verbatim passages from your posts.
- **Keep vs. Don't Copy:** your style on one side, your slips on the other.

Before saving, it asks three questions: does this sound like you, is there an older style to drop, and are there habits it shouldn't copy. Your answers go into **Author Corrections**, which override everything else in the profile.

The profile is saved to `~/.byline/profile.md`. If the current folder has a `.byline/` folder, it uses `./.byline/profile.md` instead, which is handy for a second persona. It's plain markdown, so edit it whenever you like.

### 2. Write an article

```
/byline:write-article how we cut our CI time in half with Turborepo
```

1. **Interview:** 4–8 questions, one at a time, about what you did, what broke, the numbers and your verdict. If you point it at code, notes or a project folder, it reads them and asks only about the gaps. You can say "enough" at any point.
2. **Outline:** the angle, title, sections, a target length with a reason, and a list of gaps. Nothing is drafted until you approve it.
3. **Draft and self-review** in your voice, against your profile and a checklist of generic-AI tells.
4. **Save** to `./articles/<date>-<slug>.html`. It asks before overwriting an existing file.

### 3. Paste into your blog editor

1. Open the HTML file in a browser.
2. Select from the title to the end of the article (below the dashed line), copy, and paste it into a new post.
3. Resolve the `[TODO]` markers.
4. From the metadata box at the top of the file, fill in your post settings:
   - the subtitle;
   - the topics (tags);
   - the SEO title and description;
   - the cover image, from the Unsplash, Pexels and Pixabay links. Add the photographer credit as the caption.

The article uses only simple formatting that rich-text editors handle well: headings, lists, code blocks, quotes, links, bold and italics. The subtitle and image captions live in the metadata box rather than the article, because many editors drop them on paste.

## Privacy

- Your articles and profile stay on your machine. The plugin has no code that calls a network. The only service that sees your text is the AI model you already use with Claude Code.
- Nothing is published. The plugin never posts anywhere, and it doesn't download or hotlink images.
- The profile contains short verbatim quotes from your posts. If your articles aren't public, don't commit `~/.byline/` or `./.byline/` anywhere public.

## Good to know

- **Approve the file writes.** Depending on your Claude Code permission settings, you'll be asked before the profile and each article are saved.
- **Resolve every `[TODO]` before publishing.** They mark facts only you can supply.

## Roadmap

- [x] ~~Write blog posts in your own voice: voice profile, interview, and paste-ready HTML drafts~~
- [ ] Write from source material: course notes, slides and notebooks, kept separate from your own experience

## License

MIT © Sunny Prakash
