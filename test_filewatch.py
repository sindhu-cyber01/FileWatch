from unittest.mock import patch
import filewatch_week2
import os
from filewatch_week2 import build_snapshot, save_baseline, check_changes, load_config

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

def test_invalid_check_interval_uses_default(tmp_path):
    config_file = tmp_path / "config.json"
    config_file.write_text(
        '{"check_interval": -5}',
        encoding="utf-8"
    )

    config = load_config(str(config_file))

    assert config["check_interval"] == 3

def test_invalid_ignore_patterns_use_default(tmp_path):
    config_file = tmp_path / "config.json"
    config_file.write_text(
        '{"ignore_patterns": "*.tmp"}',
        encoding="utf-8"
    )

    config = load_config(str(config_file))

    assert config["ignore_patterns"] == []

def test_initial_scan_retries_after_error(capsys):
    scan_count = 0

    def fake_build_snapshot(folder_path, ignore_patterns, scan_errors):
        nonlocal scan_count
        scan_count += 1

        if scan_count == 1:
            scan_errors.append("simulated permission error")

        return {}

    with (
        patch(
            "filewatch_week2.load_config",
            return_value={
                "ignore_patterns": [],
                "check_interval": 1
            }
        ),
        patch(
            "filewatch_week2.build_snapshot",
            side_effect=fake_build_snapshot
        ),
        patch(
            "filewatch_week2.time.sleep",
            side_effect=[None, KeyboardInterrupt]
        )
    ):
        filewatch_week2.watch_folder("test_folder")

    captured = capsys.readouterr()

    assert scan_count == 2
    assert "Initial scan incomplete. Retrying..." in captured.out
    assert "Initial scan completed successfully." in captured.out
    assert "monitoring stopped safely" in captured.out

def test_incomplete_scan_does_not_save_baseline(tmp_path, capsys):
    baseline_file = tmp_path / "baseline.json"

    def fake_build_snapshot(folder_path, ignore_patterns, scan_errors):
        scan_errors.append("Permission denied")
        return {}

    with (
        patch(
            "filewatch_week2.load_config",
            return_value={
                "ignore_patterns": [],
                "check_interval": 3
            }
        ),
        patch(
            "filewatch_week2.build_snapshot",
            side_effect=fake_build_snapshot
        )
    ):
        save_baseline(str(tmp_path), str(baseline_file))

    captured = capsys.readouterr()

    assert not baseline_file.exists()
    assert "incomplete" in captured.out.lower()

def test_incomplete_scan_skips_change_detection(tmp_path, capsys):
    baseline_file = tmp_path / "baseline.json"

    baseline_file.write_text(
        '{"file1.txt": {"hash": "abc", "size": 10, "modified_time": 100}}',
        encoding="utf-8"
    )

    def fake_build_snapshot(folder_path, ignore_patterns, scan_errors):
        scan_errors.append("Permission denied")
        return {}

    with (
        patch(
            "filewatch_week2.load_config",
            return_value={
                "ignore_patterns": [],
                "check_interval": 3
            }
        ),
        patch(
            "filewatch_week2.build_snapshot",
            side_effect=fake_build_snapshot
        )
    ):
        check_changes(str(tmp_path), str(baseline_file))

    captured = capsys.readouterr()

    assert "incomplete" in captured.out.lower()
    assert "Deleted Files:" not in captured.out
    assert "No changes detected!" not in captured.out

def test_non_finite_check_interval_uses_default(tmp_path):
    config_file = tmp_path / "config.json"

    for invalid_value in ["NaN", "Infinity", "-Infinity"]:
        config_file.write_text(
            '{"check_interval": ' + invalid_value + '}',
            encoding="utf-8"
        )

        config = load_config(str(config_file))

        assert config["check_interval"] == 3

def test_missing_folder_records_scan_error(tmp_path):
    missing_folder = tmp_path / "missing_folder"
    scan_errors = []

    snapshot = build_snapshot(
        str(missing_folder),
        [],
        scan_errors
    )

    assert snapshot == {}
    assert len(scan_errors) == 1
    assert "does not exist or is inaccessible" in scan_errors[0]

def test_snapshot_ignores_matching_files(tmp_path):
    normal_file = tmp_path / "normal.txt"
    ignored_file = tmp_path / "ignored.tmp"

    normal_file.write_text("Keep this file")
    ignored_file.write_text("Ignore this file")

    snapshot = build_snapshot(
        str(tmp_path),
        ignore_patterns=["*.tmp"]
    )

    assert "normal.txt" in snapshot
    assert "ignored.tmp" not in snapshot


def test_watch_detects_added_modified_and_deleted_files(capsys):
    initial_snapshot = {
        "modified.txt": {"hash": "old_hash"},
        "deleted.txt": {"hash": "delete_hash"}
    }

    updated_snapshot = {
        "modified.txt": {"hash": "new_hash"},
        "added.txt": {"hash": "add_hash"}
    }

    with (
        patch(
            "filewatch_week2.load_config",
            return_value={
                "ignore_patterns": [],
                "check_interval": 1
            }
        ),
        patch(
            "filewatch_week2.build_snapshot",
            side_effect=[initial_snapshot, updated_snapshot]
        ),
        patch(
            "filewatch_week2.time.sleep",
            side_effect=[None, KeyboardInterrupt]
        )
    ):
        filewatch_week2.watch_folder("test_folder")

    captured = capsys.readouterr()

    assert "[ADDED] added.txt" in captured.out
    assert "[MODIFIED] modified.txt" in captured.out
    assert "[DELETED] deleted.txt" in captured.out

def test_hmac_verification_succeeds(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    key = "a" * 64
    (tmp_path / "secret.key").write_text(key)

    baseline = tmp_path / "baseline.json"
    baseline.write_text('{"file1.txt": "abc"}')

    data = baseline.read_bytes()
    signature = filewatch_week2.generate_hmac(data)

    (tmp_path / "baseline.json.sig").write_text(signature)

    assert filewatch_week2.verify_hmac(str(baseline)) is True

def test_hmac_detects_tampering(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    key = "a" * 64
    (tmp_path / "secret.key").write_text(key)

    baseline = tmp_path / "baseline.json"
    baseline.write_text('{"file1.txt": "abc"}')

    data = baseline.read_bytes()
    signature = filewatch_week2.generate_hmac(data)

    (tmp_path / "baseline.json.sig").write_text(signature)

    baseline.write_text('{"file1.txt": "tampered"}')

    assert filewatch_week2.verify_hmac(str(baseline)) is False

def test_hmac_missing_signature_fails(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    key = "a" * 64
    (tmp_path / "secret.key").write_text(key)

    baseline = tmp_path / "baseline.json"
    baseline.write_text('{"file1.txt": "abc"}')

    assert filewatch_week2.verify_hmac(str(baseline)) is False

def test_new_baseline_creates_secret_key(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    folder = tmp_path / "test_folder"
    folder.mkdir()
    (folder / "sample.txt").write_text("FileWatch test")

    baseline_path = tmp_path / "baseline.json"

    filewatch_week2.save_baseline(
        str(folder),
        str(baseline_path)
    )

    key_path = tmp_path / "secret.key"

    assert key_path.exists()
    assert len(bytes.fromhex(key_path.read_text())) == 32
    assert baseline_path.exists()
    assert (tmp_path / "baseline.json.sig").exists()
    assert filewatch_week2.verify_hmac(str(baseline_path)) is True

def test_existing_baseline_does_not_create_replacement_key(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    folder = tmp_path / "test_folder"
    folder.mkdir()
    (folder / "sample.txt").write_text("FileWatch test")

    baseline_path = tmp_path / "baseline.json"
    signature_path = tmp_path / "baseline.json.sig"

    baseline_path.write_text('{"original": "baseline"}')
    signature_path.write_text("original-signature")

    filewatch_week2.save_baseline(
        str(folder),
        str(baseline_path)
    )

    assert not (tmp_path / "secret.key").exists()
    assert baseline_path.read_text() == '{"original": "baseline"}'
    assert signature_path.read_text() == "original-signature"
