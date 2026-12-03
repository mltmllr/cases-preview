# cases-preview

Preview of [mltmllr/cases](https://github.com/mltmllr/cases), built from the branch `portfolio-update` (PR #4) before it is merged.

- Live preview: https://mltmllr.github.io/cases-preview/
- Contains no source code; the workflow checks out mltmllr/cases and deploys the build here.
- Same rules as the live site: `noindex, nofollow`, no tracking, no cookies, no third-party resources.
- To refresh after the branch changes: Actions -> Preview to GitHub Pages -> Run workflow.
- Delete this repository once the PR is merged.

## Preview-only text edits (3 December 2026)

`preview-edits/apply.py` changes three texts in the checked-out source before the build (home hero sentence, Privatemode as in development on the Custom Agent OS page, DataLayer key-benefit heading) and adjusts the matching dist tests. Each old text must match exactly once, otherwise the build fails. These edits exist only in this preview; `mltmllr/cases` is unchanged. If Malte approves them, they have to be carried into `mltmllr/cases` separately.

Last rebuild requested for `portfolio-update` at 917122d plus the preview-only text edits.
