-- Read-only verification template. Run in a read-only session and transaction.
START TRANSACTION READ ONLY;

SELECT
    id,
    bpmn_code,
    form_code,
    effective_status,
    is_lowcode_flow,
    is_del
FROM t_bpmn_conf
WHERE form_code IN (
    'LEAVE_WMA',
    'BXSP_WMA',
    'PURCHASE_WMA',
    'DSFZH_WMA',
    'UCARREFUEl_WMA'
)
ORDER BY form_code, id;

SELECT
    UPPER(REPLACE(REPLACE(TRIM(form_code), '-', ''), '_', '')) AS normalized_form_code,
    COUNT(*) AS row_count,
    SUM(CASE WHEN effective_status = 1 AND is_del = 0 THEN 1 ELSE 0 END) AS usable_count
FROM t_bpmn_conf
GROUP BY UPPER(REPLACE(REPLACE(TRIM(form_code), '-', ''), '_', ''))
ORDER BY normalized_form_code;

ROLLBACK;

