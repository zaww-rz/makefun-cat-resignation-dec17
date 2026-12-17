from main import ENTRY, render


def test_entry_length_within_limit():
    assert 1 <= len(ENTRY) <= 200


def test_entry_word_limit():
    assert len(ENTRY.split()) <= 25


def test_entry_is_one_line_with_single_trailing_newline():
    assert "\n" not in ENTRY
    assert render() == ENTRY + "\n"
    assert render().endswith("\n")
    assert not render().endswith("\n\n")
