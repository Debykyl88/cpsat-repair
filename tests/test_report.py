import pytest

from cpsr.report import md_table


@pytest.mark.parametrize("newline", ["\n", "\r\n", "\r"])
def test_md_table_keeps_pipes_and_line_breaks_inside_cells(newline):
    table = md_table(
        ["Name | alias", f"Run{newline}count"],
        [[f"first | second{newline}third", 2], ["last", 0]],
    )
    assert table.split("\n") == [
        r"| Name \| alias | Run<br>count |",
        "|---|---|",
        r"| first \| second<br>third | 2 |",
        "| last | 0 |",
    ]


def test_md_table_preserves_backslashes_before_pipes_and_breaks():
    table = md_table(["Folder", "Pattern"], [[r"C:\work\|archive", r"a\\|b"], ["end\\\nnext", "ok"]])
    assert table.split("\n") == [
        "| Folder | Pattern |",
        "|---|---|",
        r"| C:\work\\\|archive | a\\\\\|b |",
        r"| end\\<br>next | ok |",
    ]


def test_md_table_preserves_ordinary_output():
    assert md_table(["Family", "Score"], [[r"C:\example", "50% [25-75]"]]) == (
        "| Family | Score |\n|---|---|\n| C:\\example | 50% [25-75] |"
    )
