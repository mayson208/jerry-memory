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
