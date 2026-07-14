from __future__ import annotations

from pathlib import Path

import pytest

from tests.config import SOURCE_ROOT


@pytest.mark.evidence
def test_historical_activiti_xml_exception_maps_to_baseline_source(
    historical_log: str,
) -> None:
    required_log_markers = (
        "org.activiti.bpmn.exceptions.XMLException",
        "LEAVEAPPR_",
        "BpmnXMLConverter.java:280",
        "BpmnConfController.java:148",
        "ProcessApprovalServiceImpl.java:87",
        "DoButtonOperationAspect.java:65",
    )
    for marker in required_log_markers:
        assert marker in historical_log

    source_files = (
        SOURCE_ROOT / "antflow-base/src/main/java/org/activiti/bpmn/converter/BpmnXMLConverter.java",
        SOURCE_ROOT / "antflow-engine/src/main/java/org/openoa/engine/bpmnconf/controller/BpmnConfController.java",
        SOURCE_ROOT / "antflow-engine/src/main/java/org/openoa/engine/bpmnconf/service/biz/ProcessApprovalServiceImpl.java",
        SOURCE_ROOT / "antflow-engine/src/main/java/org/openoa/engine/conf/aspect/DoButtonOperationAspect.java",
    )
    missing = [str(path) for path in source_files if not Path(path).is_file()]
    assert not missing, f"Stack-trace source files missing from resolved baseline: {missing}"

