import sys
from pathlib import Path

# Add src directory to path so we can import math_utils
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from math_utils import add


def test_add():
    """Test the add function."""
    assert add(2, 3) == 5
