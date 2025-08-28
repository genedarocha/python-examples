# gdr_github_python_examples

A curated, ready-to-run collection of end‑to‑end testing and Python examples:

- Python + Playwright examples and advanced tests
- Python + Selenium examples
- Cypress E2E tests (two sample suites)
- General Python examples and utilities

## What's inside

- `examples/`: 20 Python examples (control flow, data structures, file I/O, web scraping, basic testing)
- `python-with-playwright/`: 20 Playwright examples + 10 advanced tests (`pytest` style)
- `python-with-selenium/`: 3 Selenium basics (setup, find, waits)
- `python-with-x-examples/`: 20 X (Twitter) automation/analysis examples
- `cypress/`: 3 Cypress E2E examples (search, forms, API)
- `cypress-test-repo/`: A larger Cypress sample suite (tests 04–20)
- `simple_mcp/`: Minimal MCP server integration examples

## Prerequisites

- Python 3.9+
- Node.js 18+ and npm
- macOS, Linux, or Windows

## Quick start

Clone and enter the project directory, then choose the stack you want to run.

### Python basics (from `examples/`)
```bash
# (optional) create a venv
python3 -m venv .venv && source .venv/bin/activate

# run a sample
python examples/01_hello_world.py
python examples/18_web_scraping.py
```

### Playwright (Python)
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r python-with-playwright/requirements.txt

# run a single example
python python-with-playwright/examples/01_basic_navigation.py

# run advanced pytest-style tests
pytest -q python-with-playwright/examples/test_01_advanced.py
```

### Selenium (Python)
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r python-with-selenium/requirements.txt

# run a sample
python python-with-selenium/examples/03_explicit_waits.py
```

### Cypress
```bash
npm ci

# open interactive runner
npx cypress open

# run headless suites
npx cypress run --spec cypress/e2e/01_basic_search.cy.js
npx cypress run --config-file cypress-test-repo/cypress.config.js
```

## Tips

- If browsers/drivers are missing, install them per stack (e.g., Playwright may prompt to install browsers; Selenium may require a compatible Chrome/driver).
- Use virtual environments to isolate Python dependencies.
- See each folder's `README.md` for stack-specific notes.

## Repo structure (abridged)
```text
.
├─ examples/
├─ python-with-playwright/
├─ python-with-selenium/
├─ python-with-x-examples/
├─ cypress/
├─ cypress-test-repo/
├─ simple_mcp/
└─ README.md
```

## Contributing

PRs welcome for new examples or improvements. Keep examples small, runnable, and well-named.

## Links

- Portfolio: https://genedarocha.com
- Voxstar: https://voxstar.com
