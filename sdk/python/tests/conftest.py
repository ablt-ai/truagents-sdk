"""Shared fixtures for unit tests."""

import httpx2

# respx still imports httpx. Alias first so the mock and this package share
# one set of classes. The respx pytest plugin is disabled in pyproject so it
# does not import httpx before this runs.
httpx2.alias_httpx()
