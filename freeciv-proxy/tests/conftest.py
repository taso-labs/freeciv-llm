"""Shared pytest configuration for the freeciv-proxy test suite.

Some modules validate configuration when constructed — StateCache raises if
CACHE_HMAC_SECRET is unset — so a test that overrides an environment variable
and does not restore it breaks every test that runs afterwards. The autouse
fixture below restores os.environ after each test to contain that.
"""

import os

import pytest

# Defaults for variables the proxy requires at construction time. setdefault keeps
# any value already exported by CI or the developer's shell.
_TEST_ENV_DEFAULTS = {
    'CACHE_HMAC_SECRET': '8dc50280f151af309d728c951584576f205688dc82d7d295174f2ef1b3e32181',
    'LLM_API_TOKENS': 'test-token-123',
    'API_KEY_SECRET': 'test-api-key-secret-for-testing-purposes',
}

for _key, _value in _TEST_ENV_DEFAULTS.items():
    os.environ.setdefault(_key, _value)


@pytest.fixture(autouse=True)
def restore_os_environ():
    """Snapshot os.environ before each test and restore it afterwards."""
    snapshot = os.environ.copy()
    try:
        yield
    finally:
        os.environ.clear()
        os.environ.update(snapshot)
