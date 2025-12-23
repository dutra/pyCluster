from __future__ import annotations

import importlib.metadata

import pycluster as m


def test_version():
    assert importlib.metadata.version("pycluster") == m.__version__
