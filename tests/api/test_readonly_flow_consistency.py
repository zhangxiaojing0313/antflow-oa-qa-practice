from __future__ import annotations

import pytest

from tests.config import EXPECTED_API_CODES


@pytest.mark.api
def test_diy_form_code_api_has_strict_contract(api_snapshot: dict) -> None:
    response = api_snapshot["response"]
    body = response["body"]

    assert response["status"] == 200
    assert response["contentType"].lower().startswith("application/json")
    assert isinstance(body, dict)
    assert body["success"] is True
    assert body["code"] == 200
    assert isinstance(body.get("requestId"), str) and body["requestId"].strip()
    assert body.get("needRetry") is False
    assert isinstance(body["data"], list) and body["data"]

    for item in body["data"]:
        assert set(item) >= {"key", "type", "value"}
        assert isinstance(item["key"], str) and item["key"].strip()
        assert item["type"] == "DIY"
        assert isinstance(item["value"], str) and item["value"].strip()

    actual_codes = {item["key"] for item in body["data"]}
    assert actual_codes == EXPECTED_API_CODES


@pytest.mark.api
@pytest.mark.db
def test_api_codes_are_backed_by_effective_database_configs(
    api_snapshot: dict, db_snapshot: dict
) -> None:
    api_codes = {item["key"] for item in api_snapshot["response"]["body"]["data"]}
    effective_db_codes = {
        item["form_code"]
        for item in db_snapshot["configs"]
        if item["effective_status"] == 1 and item["is_del"] == 0
    }
    missing = sorted(api_codes - effective_db_codes)
    assert not missing, (
        "API exposed DIY form codes without an effective, non-deleted t_bpmn_conf "
        f"record: {missing}"
    )

