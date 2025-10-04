.PHONY: run lint format

# Default target
.DEFAULT_GOAL := help

# Variables
PYTHON := python
MANAGE := $(PYTHON) manage.py

help:  ## Show this help message
	@echo "Available commands:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-15s\033[0m %s\n", $$1, $$2}'

run:  ## Start Django development server
	$(MANAGE) runserver
