"""The look check must find what makes a screen hard to read, and leave a good one alone."""

import runpy
from pathlib import Path

CHECK = runpy.run_path(
    str(Path(__file__).parents[1] / "skills/dashboard-ui/scripts/check_look.py")
)["check"]
GOOD = (
    ":root { --ink: #F4F5FB; --soft: #A6A9C4; --card: #1A1930;"
    " --good: #4FD39A; --good-soft: rgba(25,158,112,0.18); }"
)


def test_a_readable_look_passes_in_css_and_javafx() -> None:
    assert CHECK(GOOD) == []
    assert CHECK(GOOD.replace("--", "-").replace(":root", ".root")) == []


def test_faint_text_is_found_also_in_a_second_theme() -> None:
    wrong = CHECK(GOOD + ".light { --ink: #16172C; --card: #FFFFFF; }")
    assert any(".light" in w and "'soft' on card" in w for w in wrong)


def test_a_color_outside_the_block_is_found() -> None:
    assert "#FF0000" in CHECK(GOOD + ".x { color: #FF0000; }")[0]


def test_no_color_block_is_a_problem() -> None:
    assert CHECK(".x { color: red; }")
