from __future__ import annotations

import os
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SOURCE_ROOT = Path(
    os.getenv("ANTFLOW_SOURCE_ROOT", PROJECT_ROOT / "source" / "AntFlow-activiti")
).resolve()
BASE_URL = os.getenv("ANTFLOW_BASE_URL", "http://127.0.0.1:7001").rstrip("/")
API_PATH = "/bpmnBusiness/getDIYFormCodeList"
HISTORICAL_LOG = Path(
    os.getenv("ANTFLOW_HISTORICAL_LOG", SOURCE_ROOT / "run.log")
).resolve()

EXPECTED_API_CODES = {
    "LEAVE_WMA",
    "BXSP_WMA",
    "PURCHASE_WMA",
    "DSFZH_WMA",
    "UCARREFUEl_WMA",
}
DB_FORM_CODES = ("LEAVEAPPR", *sorted(EXPECTED_API_CODES))


def mysql_connector_jar() -> Path:
    configured = os.getenv("ANTFLOW_MYSQL_CONNECTOR_JAR")
    candidates: list[Path] = []
    if configured:
        candidates.append(Path(configured))
    candidates.extend(
        sorted(
            (Path.home() / ".m2" / "repository" / "mysql" / "mysql-connector-java").glob(
                "*/mysql-connector-java-*.jar"
            ),
            reverse=True,
        )
    )
    for candidate in candidates:
        if candidate.is_file():
            return candidate.resolve()
    raise FileNotFoundError(
        "MySQL Connector/J was not found. Set ANTFLOW_MYSQL_CONNECTOR_JAR."
    )

