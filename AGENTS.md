# Agent instructions

## Scope
Build and maintain the TSIS #01 multilingual personal website for Gridassov Vilen. Keep the public repository free of secrets and private data.

## Commands
- Run locally: `python -m http.server 8000 --directory src`
- Open locally: `http://localhost:8000`
- Validate JSON: `python -m json.tool submission.json`
- Validate HTML/CSS/JS by opening the site in a browser and using browser developer tools.

## Conventions
- Use UTF-8 across source and documentation.
- Keep essential content complete in Kazakh, Russian and English.
- Put language buttons on every main page with `data-testid="lang-kk"`, `data-testid="lang-ru"` and `data-testid="lang-en"`.
- Use semantic HTML and meaningful page titles.
- Do not add analytics, secrets, private photos, credentials or unnecessary personal identifiers.

## Acceptance criteria
- The site has sections for introduction, education, subjects, activities, projects, plans, contact and privacy.
- Language switching changes `html lang` and visible translated text.
- The layout has no horizontal scrolling at 375 px.
- Every public URL and asset uses HTTPS.
- All source, evidence and submission metadata remain traceable in the repository.
