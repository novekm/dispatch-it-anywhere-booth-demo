from relnotes import format_notes


def test_groups_features_and_fixes():
    notes = format_notes(["feat: add search", "fix: handle a crash"])
    assert "## Features\n- add search" in notes
    assert "## Fixes\n- handle a crash" in notes


def test_unknown_kind_goes_to_other():
    assert "## Other\n- tidy up" in format_notes(["chore: tidy up"])


def test_blank_lines_are_skipped():
    notes = format_notes(["feat: add search", "", "fix: a crash", "   "])
    assert "## Features\n- add search" in notes
    assert "## Fixes\n- a crash" in notes
    assert "## Other" not in notes
