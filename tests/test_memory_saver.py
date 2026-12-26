import runpy
from pathlib import Path

SAVER = Path(__file__).parents[1] / "memory_saver.py"


def update_index(index):
    update = runpy.run_path(str(SAVER))["update_session_index"]
    update.__globals__.update(INDEX_FILE=str(index), get_today=lambda: "2030-01-02")
    update()
    return index.read_text(encoding="utf-8")


def test_a_new_day_goes_to_the_top_of_the_table_once(tmp_path):
    index = tmp_path / "_INDEX.md"
    old = "| [[2030-01-01\\|2030-01-01]] | Old day |\n"
    index.write_text("# Log\n\n| Date | Summary |\n|------|---------|\n" + old, encoding="utf-8")
    new = "| [[2030-01-02\\|2030-01-02]] | Not summarized yet |\n"
    assert update_index(index).endswith("|------|---------|\n" + new + old)
    assert update_index(index).count("Not summarized yet") == 1


def test_a_missing_index_is_created_as_a_table(tmp_path):
    text = update_index(tmp_path / "_INDEX.md")
    assert "| Date | Summary |\n|------|---------|\n| [[2030-01-02" in text


def test_the_home_page_changes_once_a_day_and_a_new_day_has_no_empty_form(tmp_path):
    saver = runpy.run_path(str(SAVER))
    home = tmp_path / "00-HOME.md"
    home.write_text("# Home\n**Last updated:** 2030-01-01 11:00\n", encoding="utf-8")
    settings = {
        "VAULT": str(tmp_path),
        "SESSIONS_DIR": str(tmp_path),
        "get_today": lambda: "2030-01-02",
    }
    saver["update_home_dashboard"].__globals__.update(settings)
    saver["update_home_dashboard"]()
    assert home.read_text(encoding="utf-8") == "# Home\n**Last updated:** 2030-01-02\n"
    saver["ensure_session_file"]()
    assert (tmp_path / "2030-01-02.md").read_text(encoding="utf-8") == "# Session — 2030-01-02\n"
