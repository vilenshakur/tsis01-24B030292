# Design

## Sitemap and wireframes
The site is a single-page website with a top navigation and anchor links:
1. Introduction
2. Education
3. Subjects
4. Activities
5. Projects
6. Plans
7. Contact
8. Privacy

Desktop: horizontal navigation, two-column hero and content grids. Mobile: compact header, menu button, stacked cards and no fixed-width content.

## UML diagrams
Editable sources are stored in `docs/diagrams/use-case.mmd`, `docs/diagrams/component.mmd`, `docs/diagrams/sitemap.mmd`, `docs/diagrams/wireframe-desktop.mmd` and `docs/diagrams/wireframe-mobile.mmd`.

## Architecture and page structure
The deployed unit contains `index.html`, `styles.css` and `script.js`. HTML defines semantic structure and translation keys, CSS provides responsive presentation, and JavaScript updates text and `html lang`.

## Navigation
Anchor navigation provides direct access to sections. A compact menu appears below 800 px and closes after a link is selected.

## Language switching
Three buttons use stable test IDs. Selecting a language reads a JavaScript dictionary, updates every `[data-i18n]` element, changes `document.documentElement.lang`, updates the document title and saves the choice in localStorage.

## Storage
Only the selected language is stored locally. The site has no server, database or personal-data collection.

## Design decisions and trade-offs
1. A static site avoids a backend and private-data surface, but it cannot provide dynamic accounts or server-side forms.
2. JavaScript dictionaries keep translations close to the interface and enable immediate switching, but require a manual translation review and leave a visible English fallback before JavaScript runs.
3. Vanilla JavaScript avoids framework dependencies and hosting complexity, but component reuse is less automated than in a framework.

## Reused components
No third-party UI component, photograph or icon library is reused. The layout, CSS and JavaScript are original to this project.

