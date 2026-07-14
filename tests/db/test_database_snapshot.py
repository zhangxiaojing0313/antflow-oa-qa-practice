from __future__ import annotations

import pytest


@pytest.mark.db
def test_required_workflow_schema_and_read_only_probe(db_snapshot: dict) -> None:
    assert db_snapshot["readOnly"] is True
    schema = {(row["table_name"], row["column_name"]) for row in db_snapshot["schema"]}
    required = {
        ("t_bpmn_conf", "form_code"),
        ("t_bpmn_conf", "effective_status"),
        ("t_bpmn_conf", "is_lowcode_flow"),
        ("t_bpmn_conf", "is_del"),
        ("t_bpmn_node", "conf_id"),
        ("t_bpmn_node_personnel_conf", "bpmn_node_id"),
        ("t_bpmn_node_personnel_empl_conf", "bpmn_node_personne_id"),
    }
    assert required <= schema

    summary = db_snapshot["summary"]
    assert len(summary) == 1
    assert summary[0]["total_count"] >= 1
    assert summary[0]["effective_count"] >= 1
    assert summary[0]["not_deleted_count"] >= summary[0]["effective_count"]


@pytest.mark.db
def test_leaveappr_has_effective_config_and_personnel_graph(db_snapshot: dict) -> None:
    configs = [row for row in db_snapshot["configs"] if row["form_code"] == "LEAVEAPPR"]
    assert configs, "No t_bpmn_conf row exists for LEAVEAPPR"
    effective = [row for row in configs if row["effective_status"] == 1 and row["is_del"] == 0]
    assert effective, "LEAVEAPPR has no effective, non-deleted configuration"

    graph = next(row for row in db_snapshot["nodeSummary"] if row["form_code"] == "LEAVEAPPR")
    assert graph["node_count"] >= 2
    assert graph["personnel_rule_count"] >= 1
    assert graph["personnel_employee_count"] >= 1

