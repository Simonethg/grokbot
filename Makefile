# Same scripts as the pre-commit hook and CI. Needs Python 3.9 or later, and nothing else to install.
PYTHON ?= python3
export PYTHONDONTWRITEBYTECODE = 1

.PHONY: check lint sanitize structure evals test secrets hooks

check: lint sanitize structure evals test ## Everything except gitleaks

lint: ## Syntax of the scripts, plus shellcheck if it is installed
	$(PYTHON) -c "import ast, glob; [ast.parse(open(f, encoding='utf-8').read(), f) for d in ('scripts', 'tests', 'evals') for f in glob.glob(d + '/*.py')]"
	sh -n .githooks/pre-commit
	@if command -v shellcheck >/dev/null 2>&1; then shellcheck .githooks/pre-commit; else echo "shellcheck is not installed: skipped"; fi

sanitize: ## Private data and keys
	$(PYTHON) scripts/check-sanitization.py

structure: ## Presets, links, placeholders and translations
	$(PYTHON) scripts/validate.py

evals: ## Evaluation cases are well formed (runs no model)
	$(PYTHON) evals/grade.py --check

test: ## Tests of the scripts, the hook and the fixtures
	$(PYTHON) -m unittest discover -s tests

secrets: ## Full history with gitleaks
	gitleaks git --no-banner --redact .

hooks: ## Turn on the pre-commit hook in this copy
	git config core.hooksPath .githooks
