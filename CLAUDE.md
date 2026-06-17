# Sollo Web — Claude Guidelines

## Git workflow

- **Always branch from `main`** before starting any work. Never commit directly to `main` or work on a detached/orphan branch.
- Branch naming: `feat/<SOL-id>-<short-description>` (e.g. `feat/SOL-121-navbar-typography`).
- Keep local `main` up to date (`git pull origin main`) before cutting a new branch.
- After committing, push the branch and open a GitHub pull request against `main`.
- If a branch was cut incorrectly (wrong base), cherry-pick the work commits onto a fresh branch from `main` rather than rebasing an orphan.

## Project structure

Plain HTML/CSS project — no build step, no framework. All styles are inline `<style>` blocks per HTML file. Changes deploy via Vercel on merge to `main`.

Files: `index.html`, `about.html`, `sources.html`, `terms.html`, `privacy.html`, `contact.html`, `form.html`, `contact.html`

## Linear

- Link completed work to a Linear issue in the `sollo-web` project.
- If no matching issue exists, create one (marked Done) documenting what was done.
- Branch names should reference the SOL id when applicable.
