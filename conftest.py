"""Test configuration for hello-tdd.

Ensures the project root is importable so tests can do ``from fizzbuzz import fizzbuzz``
regardless of the directory pytest is invoked from.
"""

import os
import sys

_PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if _PROJECT_ROOT not in sys.path:
    sys.path.insert(0, _PROJECT_ROOT)
