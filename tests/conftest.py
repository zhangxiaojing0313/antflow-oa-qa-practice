from __future__ import annotations

import hashlib
import json
import os
import subprocess
from pathlib import Path

import pytest
import requests

from tests.config import API_PATH, BASE_URL, DB_FORM_CODES, HISTORICAL_LOG, mysql_connector_jar


@pytest.fixture(scope="session")
def evidence_dir() -> Path:
    path = Path(os.getenv("ANTFLOW_EVIDENCE_DIR", "reports/current/evidence"))
    path.mkdir(parents=True, exist_ok=True)
    return path.resolve()


@pytest.fixture(scope="session")
def api_snapshot(evidence_dir: Path) -> dict:
    response = requests.get(f"{BASE_URL}{API_PATH}", timeout=10)
    snapshot = {
        "request": {"method": "GET", "path": API_PATH},
        "response": {
            "status": response.status_code,
            "contentType": response.headers.get("Content-Type", ""),
            "body": response.json(),
        },
    }
    (evidence_dir / "api-snapshot.json").write_text(
        json.dumps(snapshot, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return snapshot


@pytest.fixture(scope="session")
def db_snapshot(evidence_dir: Path) -> dict:
    required = ("ANTFLOW_DB_URL", "ANTFLOW_DB_USER", "ANTFLOW_DB_PASSWORD")
    missing = [name for name in required if not os.getenv(name)]
    assert not missing, f"Missing database environment variables: {', '.join(missing)}"

    probe = Path(__file__).resolve().parent / "db" / "AntflowReadOnlyDbProbe.java"
    command = ["java", "-cp", str(mysql_connector_jar()), str(probe)]
    env = os.environ.copy()
    env["ANTFLOW_FORM_CODES"] = ",".join(DB_FORM_CODES)
    result = subprocess.run(
        command,
        cwd=probe.parent,
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=60,
        check=False,
    )
    assert result.returncode == 0, "Read-only database probe failed: " + result.stderr.strip()
    snapshot = json.loads(result.stdout)
    (evidence_dir / "db-snapshot.json").write_text(
        json.dumps(snapshot, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return snapshot


@pytest.fixture(scope="session")
def historical_log(evidence_dir: Path) -> str:
    assert HISTORICAL_LOG.is_file(), "Historical log is required but was not found."
    raw = HISTORICAL_LOG.read_bytes()
    if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
        text = raw.decode("utf-16", errors="strict")
        encoding = "utf-16-with-bom"
    else:
        text = raw.decode("utf-8", errors="strict")
        encoding = "utf-8"
    safe_markers = (
        "XMLException",
        "LEAVEAPPR_",
        "BpmnXMLConverter.java:280",
        "BpmnConfController.java:148",
        "ProcessApprovalServiceImpl.java:87",
        "DoButtonOperationAspect.java:65",
    )
    lines = [line for line in text.splitlines() if any(item in line for item in safe_markers)]
    evidence = {
        "source": "[EXTERNAL_HISTORICAL_LOG]",
        "sha256": hashlib.sha256(raw).hexdigest().upper(),
        "classification": "HISTORICAL_EVIDENCE_NOT_LIVE_REPRODUCTION",
        "encoding": encoding,
        "matchingLineCount": len(lines),
        "safeSnippets": lines[:30],
    }
    (evidence_dir / "historical-log-evidence.json").write_text(
        json.dumps(evidence, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return text

