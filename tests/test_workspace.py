
import pytest

from app.tools.workspace import (
    list_workspace_files,
    read_workspace_file,
    search_workspace,
    _safe_path
)


def test_workspace_listing_returns_list():
    files = list_workspace_files()
    assert isinstance(files, list)


def test_read_workspace_file():
    content = read_workspace_file("login.py")
    assert "def login" in content


def test_search_workspace():
    results = search_workspace("login")
    assert len(results) > 0


def test_safe_path_rejects_parent_traversal():
    with pytest.raises(ValueError):
        _safe_path("../../.env")


def test_read_nonexistent_file():
    with pytest.raises(FileNotFoundError):
        read_workspace_file("does_not_exist.py")
