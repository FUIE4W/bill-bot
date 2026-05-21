POETRY := python -m poetry

help: ## display this help message
	@echo "Please use \`make <target>' where <target> is one of"
	@grep '^[a-zA-Z]' ${MAKEFILE_LIST} | sort | awk -F ':.*?## ' 'NF==2 {printf "\033[36m  %-25s\033[0m %s\n", $$1, $$2}'


all: format static

format: ## Format code
	black src
	isort src

format_check: ## Check code formatting
	black --check src
	isort src --check-only

static: ## Run static analysis
	flake8 src
	mypy src

test: ## Run tests
	pytest --cov-report term-missing --cov=src src

test_coverage: ## Test coverage
	coverage run --source src -m pytest src && coverage report -m | tee .coverage_report

scan: ## Scan code (Semgrep + safety check deps)
	semgrep --config "p/bandit" --config "p/owasp-top-ten" src
	$(POETRY) run pip freeze > .requirements-scan.txt && \
	$(POETRY) run safety check --policy-file .safety-policy.yml --full-report -r .requirements-scan.txt; \
	status=$$?; rm -f .requirements-scan.txt; exit $$status

pre_commit: ## Run pre-commit
	pre-commit install
	pre-commit run --all-files

install: ## install
	$(POETRY) install --no-root --with dev

install.pre_commit: ## install pre-commit
	pre-commit install

# Flags

.PHONY: *
