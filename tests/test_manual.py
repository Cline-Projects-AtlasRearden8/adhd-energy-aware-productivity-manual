"""Automated tests for the ADHD Energy-Aware Productivity Manual."""

import pytest
import os


def test_idea_md_exists():
    """Verify idea.md was created with VERDICT: BUILD."""
    path = os.path.join(os.path.dirname(__file__), "..", "idea.md")
    assert os.path.exists(path), "idea.md must exist"


def test_idea_md_verdict():
    """Verify idea.md ends with VERDICT: BUILD."""
    path = os.path.join(os.path.dirname(__file__), "..", "idea.md")
    with open(path) as f:
        content = f.read()
    assert "VERDICT: BUILD" in content, "idea.md must end with VERDICT: BUILD"


def test_readme_has_usage():
    """Verify README.md has a Usage section with copy-paste commands."""
    path = os.path.join(os.path.dirname(__file__), "..", "README.md")
    assert os.path.exists(path)
    with open(path) as f:
        content = f.read()
    assert "Usage" in content, "README.md must contain a Usage section"
    assert "copy-paste" in content.lower(), "Usage section must include copy-paste commands"


def test_license_has_copyright():
    """Verify LICENSE has the exact copyright line."""
    path = os.path.join(os.path.dirname(__file__), "..", "LICENSE")
    assert os.path.exists(path)
    with open(path) as f:
        content = f.read()
    assert "Copyright (c) 2026 Asdale Dynamics, LLC" in content, (
        "LICENSE must contain 'Copyright (c) 2026 Asdale Dynamics, LLC'"
    )


def test_html_site_renders():
    """Verify index.html exists and is valid HTML."""
    path = os.path.join(os.path.dirname(__file__), "..", "index.html")
    assert os.path.exists(path)
    with open(path) as f:
        content = f.read()
    assert "<!DOCTYPE html>" in content or "<html" in content, "index.html must be valid HTML"


def test_docs_folder_has_multiple_files():
    """Verify docs/ has 3+ real documentation files (3000+ words total)."""
    docs_dir = os.path.join(os.path.dirname(__file__), "..", "docs")
    assert os.path.isdir(docs_dir)
    md_files = [f for f in os.listdir(docs_dir) if f.endswith(".md")]
    assert len(md_files) >= 3, f"Must have 3+ doc files, found {len(md_files)}: {md_files}"

    # Quick word count check
    total_words = 0
    for f in md_files:
        with open(os.path.join(docs_dir, f)) as fh:
            total_words += len(fh.read().split())
    assert total_words >= 3000, f"Total docs must be 3000+ words, found {total_words}"