# sollo-web

Landing page for [Sollomy](https://sollomy.com), a mobile app that helps people find Japanese government support programs.

Single static HTML page. No build step.

## Running locally

```bash
npx serve .
```

Then open [http://localhost:3000](http://localhost:3000).

## Deploying

Deployed on Vercel. Push to `main` and Vercel picks it up automatically.

## Languages

The page detects the visitor's browser language and switches automatically. Supported: English, 日本語, 中文, Tiếng Việt, 한국어, Español, Português.

## Updating store links

Search for `href="#"` in `index.html`. Two instances, one for App Store and one for Google Play.
