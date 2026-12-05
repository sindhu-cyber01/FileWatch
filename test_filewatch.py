import os
from filewatch_week2 import build_snapshot, save_baseline, check_changes


def test_snapshot_includes_files(tmp_path):
    file1 = tmp_path / "file1.txt"
    file1.write_text("Hello")

    snapshot = build_snapshot(str(tmp_path))

    assert "file1.txt" in snapshot

def test_snapshot_includes_subfolders(tmp_path):
    subfolder = tmp_path / "subfolder"
    subfolder.mkdir()

    file1 = subfolder / "nested.txt"
    file1.write_text("Nested file")

    snapshot = build_snapshot(str(tmp_path))

    assert os.path.join("subfolder", "nested.txt") in snapshot

def test_unchanged_folder(tmp_path, capsys):
    folder = tmp_path / "monitored"
    folder.mkdir()

    file1 = folder / "file1.txt"
    file1.write_text("Hello")

    baseline = tmp_path / "baseline.json"

    save_baseline(str(folder), str(baseline))
    check_changes(str(folder), str(baseline))

    captured = capsys.readouterr()

    assert "No changes detected!" in captured.out

def test_added_file_detection(tmp_path, capsys):
    file1 = tmp_path / "file1.txt"
    file1.write_text("Hello")

    baseline = tmp_path / "baseline.json"
    save_baseline(str(tmp_path), str(baseline))

    file2 = tmp_path / "file2.txt"
    file2.write_text("New file")

    check_changes(str(tmp_path), str(baseline))

    captured = capsys.readouterr()

    assert "file2.txt" in captured.out
    assert "Added Files:" in captured.out

def test_modified_file_detection(tmp_path, capsys):
    file1 = tmp_path / "file1.txt"
    file1.write_text("Original content")

    baseline = tmp_path / "baseline.json"
    save_baseline(str(tmp_path), str(baseline))

    file1.write_text("Modified content")

    check_changes(str(tmp_path), str(baseline))

    captured = capsys.readouterr()

    assert "file1.txt" in captured.out
    assert "Modified Files:" in captured.out

def test_deleted_file_detection(tmp_path, capsys):
    file1 = tmp_path / "file1.txt"
    file1.write_text("Hello")

    baseline = tmp_path / "baseline.json"
    save_baseline(str(tmp_path), str(baseline))

    file1.unlink()

    check_changes(str(tmp_path), str(baseline))

    captured = capsys.readouterr()

    assert "file1.txt" in captured.out
    assert "Deleted Files:" in captured.out

def test_snapshot_includes_file_metadata(tmp_path):
    test_file = tmp_path / "sample.txt"
    test_file.write_text("Hello FileWatch")

    snapshot = build_snapshot(tmp_path)

    assert snapshot["sample.txt"]["size"] == 15
    assert "modified_time" in snapshot["sample.txt"]
    assert "hash" in snapshot["sample.txt"]