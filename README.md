# harshsingh.dev

A personal writing site built with Hugo and published via GitHub Pages.

## Write

Edit the home and section introductions in `content/`. Keep unpublished work in `drafts/professional/` or `drafts/personal/`. These folders are ignored by Git.

A post uses Markdown with TOML front matter:

```toml
+++
title = "What does an API promise?"
date = 2026-12-29
draft = false
+++
```

When ready to publish, move the file to the corresponding section in `content/` and set `draft = false`. Everything tracked in this repository, including Git history, is public. Keep private writing and original photos outside tracked paths.

## Resume

Replace `static/resume/Harsh_Singh_Resume.pdf` and `static/resume/Harsh_Singh_Resume.md` together when updating the resume. The homepage navigation links to the PDF, and `llms.txt` links to both formats. Both files are public.

## Preview and test

Install Hugo 0.173.2, Make and Python 3. A local Hugo executable in `.tools/hugo` is used automatically if present.

- `make preview` builds the local preview at `_preview/index.html`, including drafts.
- `make test` checks both the preview and production build.
- `make build` builds the public website in `_site/`.

## Publish

Commit your reviewed source changes on `master` and run `git push`. GitHub Actions builds, tests and deploys the public website. The generated folders stay untracked. RSS and the agent-friendly Markdown pages are regenerated on each deployment.

- [Website](https://harshsingh.dev/)
- [RSS](https://harshsingh.dev/feed.xml)
- [For Agents](https://harshsingh.dev/llms.txt)

## Search indexing

The production build includes `robots.txt`, an XML sitemap, canonical HTML URLs, page descriptions, and structured data for the author and published articles. Each post can specify a short `description` in its front matter.

Verify the domain in [Google Search Console](https://search.google.com/search-console/) and submit `https://harshsingh.dev/sitemap.xml`. Use URL Inspection for the homepage or an important new post. Search engines control the timing and whether a page is indexed.
