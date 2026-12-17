"""Tests for parsing GenAI morphosyntax TSV output."""

import pytest

from cltk.morphosyntax.utils import _parse_tsv_table, _strip_markdown_emphasis


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("_in_", "in"),
        ("*pars*", "pars"),
        ("**pars**", "pars"),
        ("__pars__", "pars"),
        ("`pars`", "pars"),
        (" _in_ ", "in"),
    ],
)
def test_strip_markdown_emphasis_removes_wrapping_markers(
    raw: str, expected: str
) -> None:
    """Strip one pair of emphasis markers wrapping the whole value."""
    assert _strip_markdown_emphasis(raw) == expected


@pytest.mark.parametrize(
    "raw",
    ["_", "__", "in_situ", "_in", "in", "πάσχω", "Case=Acc|Number=Plur"],
)
def test_strip_markdown_emphasis_keeps_other_values(raw: str) -> None:
    """Leave UD empty markers, internal underscores and plain values unchanged."""
    assert _strip_markdown_emphasis(raw) == raw


def test_parse_tsv_table_strips_markdown_from_fields() -> None:
    """Parse a fenced TSV answer whose fields are wrapped in Markdown."""
    tsv = (
        "```\n"
        "FORM\tLEMMA\tUPOS\tFEATS\n"
        "in\t_in_\t**ADP**\t_\n"
        "partes\t*pars*\tNOUN\tCase=Acc|Number=Plur\n"
        "```"
    )
    rows = _parse_tsv_table(tsv)
    assert rows[0] == {"form": "in", "lemma": "in", "upos": "ADP", "feats": "_"}
    assert rows[1]["lemma"] == "pars"
    assert rows[1]["feats"] == "Case=Acc|Number=Plur"
