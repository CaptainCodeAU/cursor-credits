"""Tests for the main module and core functionality."""

import pytest
from cursor_credits import hello
from cursor_credits.main import main

def test_hello() -> None:
    """Test the hello function includes the project name."""
    assert "cursor_credits" in hello()

def test_main_output(capsys: pytest.CaptureFixture[str]) -> None:
    """Test the output of the main function."""
    main()
    captured = capsys.readouterr()
    assert "cursor_credits" in captured.out
    assert captured.err == ""
