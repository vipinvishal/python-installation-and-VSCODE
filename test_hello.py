import subprocess
import sys


def test_hello_output():
    """Test that hello.py prints the correct message."""
    result = subprocess.run(
        [sys.executable, "hello.py"],
        capture_output=True,
        text=True
    )
    assert result.returncode == 0, "Script should exit with code 0"
    assert "Hello Team!" in result.stdout, f"Expected 'Hello Team!' in output, got: {result.stdout}"


def test_hello_is_string():
    """Test that the output is a non-empty string."""
    result = subprocess.run(
        [sys.executable, "hello.py"],
        capture_output=True,
        text=True
    )
    output = result.stdout.strip()
    assert isinstance(output, str), "Output should be a string"
    assert len(output) > 0, "Output should not be empty"
