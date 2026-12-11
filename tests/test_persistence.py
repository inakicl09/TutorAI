"""persistence.py talks to Supabase Storage over HTTP, so these tests mock
`requests` instead of needing a real bucket."""

import os
import sqlite3
from unittest.mock import MagicMock, patch

import pytest
import requests

from tutorai import config, persistence, users


@pytest.fixture(autouse=True)
def reset_persistence_state(monkeypatch):
    monkeypatch.setattr(persistence, "_uploads_enabled", False)
    monkeypatch.setattr(persistence, "_last_uploaded_signature", None)
    monkeypatch.setattr(persistence, "_last_snapshot_time", 0.0)
    monkeypatch.setattr(persistence, "_last_error", None)
    monkeypatch.setattr(persistence, "_restore_failed", False)
    monkeypatch.setattr(persistence, "_offline_baseline", None)
    monkeypatch.setattr(persistence, "_last_retry_time", 0.0)
    monkeypatch.setattr(persistence, "_permanently_disabled", False)
    # Retries must never start the real background upload thread in tests.
    monkeypatch.setattr(persistence, "start_background_sync", lambda: None)


@pytest.fixture
def configured(monkeypatch):
    monkeypatch.setattr(config, "SUPABASE_URL", "https://example.supabase.co")
    monkeypatch.setattr(config, "SUPABASE_SERVICE_KEY", "service-key")
    monkeypatch.setattr(config, "SUPABASE_BUCKET", "tutorai-backups")


def _response(status_code: int, content: bytes = b"", json_body=None):
    response = MagicMock()
    response.status_code = status_code
    response.ok = 200 <= status_code < 300
    response.content = content
    response.text = ""
    if json_body is None:
        response.json.side_effect = ValueError("no json")
    else:
        response.json.return_value = json_body
    return response


def test_does_nothing_without_secrets():
    with patch("tutorai.persistence.requests") as mock_requests:
        assert persistence.restore_on_startup() == "disabled"
        assert persistence.flush_now() is False
    mock_requests.get.assert_not_called()
    mock_requests.post.assert_not_called()


@pytest.mark.parametrize(
    "not_found",
    [
        _response(404),
        _response(400, json_body={"statusCode": "404", "error": "not_found"}),
    ],
)
def test_no_backup_yet_starts_fresh_and_enables_uploads(configured, tmp_path, not_found):
    os.remove(config.DB_PATH)
    with patch("tutorai.persistence.requests.get", return_value=not_found):
        assert persistence.restore_on_startup() == "fresh"
    assert persistence.uploads_enabled()


def test_network_error_disables_uploads(configured):
    users.create_student("ana", "pw", "1º ESO")
    with patch(
        "tutorai.persistence.requests.get",
        side_effect=requests.ConnectionError("offline"),
    ):
        assert persistence.restore_on_startup() == "failed"

    assert not persistence.uploads_enabled()
    assert persistence.get_last_error()
    with patch("tutorai.persistence.requests.post") as mock_post:
        assert persistence.flush_now() is False
    mock_post.assert_not_called()


def test_server_error_disables_uploads(configured):
    with patch("tutorai.persistence.requests.get", return_value=_response(500)):
        assert persistence.restore_on_startup() == "failed"
    assert not persistence.uploads_enabled()


def test_restore_writes_the_backup_over_a_missing_local_file(configured, tmp_path):
    # Build a "remote" database holding one student, then lose the local one.
    users.create_student("ana", "pw", "1º ESO")
    with open(config.DB_PATH, "rb") as db_file:
        backup_bytes = db_file.read()
    os.remove(config.DB_PATH)

    with patch(
        "tutorai.persistence.requests.get", return_value=_response(200, backup_bytes)
    ):
        assert persistence.restore_on_startup() == "restored"

    assert users.verify_login("ana", "pw")
    assert persistence.uploads_enabled()


def test_restore_rejects_a_file_that_is_not_sqlite(configured):
    with patch(
        "tutorai.persistence.requests.get", return_value=_response(200, b"<html>oops</html>")
    ):
        assert persistence.restore_on_startup() == "failed"
    assert not persistence.uploads_enabled()


def test_trusted_local_copy_is_kept_without_downloading(configured):
    with patch("tutorai.persistence.requests.get", return_value=_response(404)):
        persistence.restore_on_startup()

    with patch("tutorai.persistence.requests.get") as mock_get:
        assert persistence.restore_on_startup() == "kept_local"
    mock_get.assert_not_called()


def test_flush_uploads_a_valid_sqlite_copy_once_per_change(configured, tmp_path):
    with patch("tutorai.persistence.requests.get", return_value=_response(404)):
        persistence.restore_on_startup()

    users.create_student("ana", "pw", "1º ESO")
    with patch(
        "tutorai.persistence.requests.post", return_value=_response(200)
    ) as mock_post:
        assert persistence.flush_now() is True
        # Unchanged file: nothing to upload.
        assert persistence.flush_now() is False

    # First flush uploads the latest copy plus an hourly snapshot.
    uploaded_urls = [c.args[0] for c in mock_post.call_args_list]
    assert uploaded_urls[0].endswith("/storage/v1/object/tutorai-backups/tutorai.db")
    assert "/snapshots/tutorai-hour-" in uploaded_urls[1]
    assert mock_post.call_args_list[0].kwargs["headers"]["x-upsert"] == "true"

    uploaded_copy = tmp_path / "uploaded.db"
    uploaded_copy.write_bytes(mock_post.call_args_list[0].kwargs["data"])
    connection = sqlite3.connect(uploaded_copy)
    try:
        assert connection.execute(
            "SELECT username FROM users WHERE username = 'ana'"
        ).fetchone() == ("ana",)
    finally:
        connection.close()


def test_failed_upload_is_reported_and_retried(configured):
    with patch("tutorai.persistence.requests.get", return_value=_response(404)):
        persistence.restore_on_startup()
    users.create_student("ana", "pw", "1º ESO")

    with patch("tutorai.persistence.requests.post", return_value=_response(503)):
        assert persistence.flush_now() is False
    assert persistence.get_last_error()

    with patch("tutorai.persistence.requests.post", return_value=_response(200)):
        assert persistence.flush_now() is True
    assert persistence.get_last_error() is None


@pytest.mark.parametrize(
    "key, expects_bearer",
    [("sb_secret_abc123", False), ("eyJhbGciOiJIUzI1NiJ9.payload.sig", True)],
)
def test_auth_headers_support_both_supabase_key_styles(monkeypatch, key, expects_bearer):
    monkeypatch.setattr(config, "SUPABASE_SERVICE_KEY", key)
    headers = persistence._auth_headers()
    assert headers["apikey"] == key
    assert ("Authorization" in headers) == expects_bearer


@pytest.mark.parametrize(
    "raw",
    [
        "https://abc.supabase.co",
        "https://abc.supabase.co/",
        "https://abc.supabase.co/rest/v1/",
        " https://abc.supabase.co/rest/v1 ",
    ],
)
def test_clean_supabase_url_keeps_only_the_project_base(raw):
    assert config.clean_supabase_url(raw) == "https://abc.supabase.co"


def test_showcase_backups_live_in_their_own_folder(configured, monkeypatch):
    """The showcase site may share the test site's Supabase secrets; its
    backups must still never read or overwrite the test site's (which hold
    real testers' data)."""
    monkeypatch.setattr(config, "BACKUP_PREFIX", "showcase/")
    assert persistence._object_url("tutorai.db").endswith(
        "/storage/v1/object/tutorai-backups/showcase/tutorai.db"
    )
    monkeypatch.setattr(config, "BACKUP_PREFIX", "")
    assert persistence._object_url("tutorai.db").endswith(
        "/storage/v1/object/tutorai-backups/tutorai.db"
    )



def _backup_bytes_with(username: str) -> bytes:
    """A real SQLite backup holding one student, built in a scratch DB."""
    import tempfile

    from tutorai import db

    original_path = config.DB_PATH
    config.DB_PATH = os.path.join(tempfile.mkdtemp(), "remote.db")
    try:
        db.init_db()
        users.create_student(username, "pw", "1º ESO")
        with open(config.DB_PATH, "rb") as backup_file:
            return backup_file.read()
    finally:
        config.DB_PATH = original_path


def test_site_reconnects_by_itself_once_supabase_is_back(configured):
    remote = _backup_bytes_with("tester_guardado")
    with patch("tutorai.persistence.requests.get", side_effect=requests.ConnectionError("paused")):
        assert persistence.restore_on_startup() == "failed"
        # First page load: still down.
        assert persistence.retry_restore_if_needed() == "failed"
    assert not persistence.uploads_enabled()

    persistence._last_retry_time = 0.0  # pretend a minute has passed
    with patch("tutorai.persistence.requests.get", return_value=_response(200, remote)):
        assert persistence.retry_restore_if_needed() == "restored"

    assert persistence.uploads_enabled()
    assert persistence.get_last_error() is None
    assert users.verify_login("tester_guardado", "pw")
    # Reconnected: no more retries.
    with patch("tutorai.persistence.requests.get") as mock_get:
        assert persistence.retry_restore_if_needed() is None
    mock_get.assert_not_called()


def test_retries_wait_between_attempts(configured):
    with patch("tutorai.persistence.requests.get", side_effect=requests.ConnectionError("paused")):
        persistence.restore_on_startup()
        persistence.retry_restore_if_needed()
    with patch("tutorai.persistence.requests.get") as mock_get:
        assert persistence.retry_restore_if_needed() is None  # within the interval
    mock_get.assert_not_called()


def test_backup_is_not_loaded_over_changes_made_while_offline(configured):
    remote = _backup_bytes_with("tester_guardado")
    with patch("tutorai.persistence.requests.get", side_effect=requests.ConnectionError("paused")):
        persistence.restore_on_startup()
        persistence.retry_restore_if_needed()  # records the startup state

    users.create_student("alumna_nueva", "pw", "1º ESO")  # someone signs up offline
    persistence._last_retry_time = 0.0
    with patch("tutorai.persistence.requests.get", return_value=_response(200, remote)):
        assert persistence.retry_restore_if_needed() == "conflict"

    assert users.username_exists("alumna_nueva")  # kept, not overwritten
    assert not users.username_exists("tester_guardado")
    assert not persistence.uploads_enabled()  # the backup isn't overwritten either
    assert "Reboot" in persistence.get_last_error()
    with patch("tutorai.persistence.requests.get") as mock_get:
        assert persistence.retry_restore_if_needed() is None  # stops retrying
    mock_get.assert_not_called()


def test_no_retry_when_the_startup_restore_worked(configured):
    with patch("tutorai.persistence.requests.get", return_value=_response(404)):
        persistence.restore_on_startup()
    with patch("tutorai.persistence.requests.get") as mock_get:
        assert persistence.retry_restore_if_needed() is None
    mock_get.assert_not_called()
