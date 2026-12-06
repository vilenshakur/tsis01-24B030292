# Testing, security and quality

## Automated checks
Automated browser checks verify language switching, `html lang`, language test IDs, section markers, 375 px overflow and document metadata. JSON syntax is validated with `python -m json.tool`.

## Manual user testing
Manual testing should include navigation, three languages, 375 px and desktop layouts, keyboard focus, readable titles and links. A second person should independently follow the main user story and report defects.

## Defects and corrections
Defects and their fixes are recorded in `tests.csv`. Key corrections already made include replacing the placeholder surname in rendered HTML and ensuring the mobile layout no longer increases the document width beyond 375 px.

## HTTPS, input validation, secrets, authentication, failure handling, backup
The deployed target must use HTTPS. The project has no form inputs or authentication. No secrets are stored. If JavaScript is unavailable, semantic English HTML remains visible; external links open in third-party services. The public GitHub repository is the source backup, with the complete local project also retained outside the repository as developer-controlled source material.

