import java.sql.*;
import java.time.*;
import java.util.*;

public class AntflowReadOnlyDbProbe {
    private static String q(String value) {
        if (value == null) return "null";
        return "\"" + value.replace("\\", "\\\\").replace("\"", "\\\"")
                .replace("\n", "\\n").replace("\r", "\\r").replace("\t", "\\t") + "\"";
    }

    private static String env(String name) {
        String value = System.getenv(name);
        if (value == null || value.isBlank()) {
            throw new IllegalStateException("Missing required environment variable: " + name);
        }
        return value;
    }

    private static List<String> formCodes() {
        String raw = env("ANTFLOW_FORM_CODES");
        List<String> values = new ArrayList<>();
        for (String item : raw.split(",")) {
            if (!item.isBlank()) values.add(item.trim());
        }
        return values;
    }

    private static String rows(ResultSet rs) throws SQLException {
        StringBuilder out = new StringBuilder("[");
        ResultSetMetaData meta = rs.getMetaData();
        boolean firstRow = true;
        while (rs.next()) {
            if (!firstRow) out.append(',');
            firstRow = false;
            out.append('{');
            for (int i = 1; i <= meta.getColumnCount(); i++) {
                if (i > 1) out.append(',');
                out.append(q(meta.getColumnLabel(i).toLowerCase(Locale.ROOT))).append(':');
                Object value = rs.getObject(i);
                if (value == null) out.append("null");
                else if (value instanceof Number || value instanceof Boolean) out.append(value);
                else out.append(q(String.valueOf(value)));
            }
            out.append('}');
        }
        return out.append(']').toString();
    }

    private static String query(Connection connection, String sql, List<String> params) throws SQLException {
        try (PreparedStatement statement = connection.prepareStatement(sql)) {
            for (int i = 0; i < params.size(); i++) statement.setString(i + 1, params.get(i));
            try (ResultSet rs = statement.executeQuery()) { return rows(rs); }
        }
    }

    public static void main(String[] args) {
        String url = env("ANTFLOW_DB_URL");
        String user = env("ANTFLOW_DB_USER");
        String password = env("ANTFLOW_DB_PASSWORD");
        List<String> codes = formCodes();
        try {
            Class.forName("com.mysql.cj.jdbc.Driver");
            try (Connection connection = DriverManager.getConnection(url, user, password)) {
                connection.setReadOnly(true);
                connection.setAutoCommit(false);
                try (Statement statement = connection.createStatement()) {
                    statement.execute("SET SESSION TRANSACTION READ ONLY");
                }

                String schema = query(connection,
                        "SELECT table_name, column_name, column_type, is_nullable, column_key " +
                        "FROM information_schema.columns WHERE table_schema = DATABASE() AND table_name IN " +
                        "('t_bpmn_conf','t_bpmn_node','t_bpmn_node_personnel_conf','t_bpmn_node_personnel_empl_conf') " +
                        "ORDER BY table_name, ordinal_position", List.of());

                String summary = query(connection,
                        "SELECT COUNT(*) AS total_count, " +
                        "SUM(CASE WHEN effective_status=1 THEN 1 ELSE 0 END) AS effective_count, " +
                        "SUM(CASE WHEN is_del=0 THEN 1 ELSE 0 END) AS not_deleted_count " +
                        "FROM t_bpmn_conf", List.of());

                String placeholders = String.join(",", Collections.nCopies(codes.size(), "?"));
                String configs = query(connection,
                        "SELECT id,bpmn_code,form_code,effective_status,is_lowcode_flow,is_del " +
                        "FROM t_bpmn_conf WHERE form_code IN (" + placeholders + ") ORDER BY form_code,id", codes);

                String nodes = query(connection,
                        "SELECT c.form_code,COUNT(DISTINCT n.id) AS node_count," +
                        "COUNT(DISTINCT pc.id) AS personnel_rule_count," +
                        "COUNT(DISTINCT pe.id) AS personnel_employee_count " +
                        "FROM t_bpmn_conf c " +
                        "LEFT JOIN t_bpmn_node n ON n.conf_id=c.id AND COALESCE(n.is_del,0)=0 " +
                        "LEFT JOIN t_bpmn_node_personnel_conf pc ON pc.bpmn_node_id=n.id AND COALESCE(pc.is_del,0)=0 " +
                        "LEFT JOIN t_bpmn_node_personnel_empl_conf pe ON pe.bpmn_node_personne_id=pc.id AND COALESCE(pe.is_del,0)=0 " +
                        "WHERE c.form_code IN (" + placeholders + ") " +
                        "GROUP BY c.form_code ORDER BY c.form_code", codes);

                connection.rollback();
                System.out.println("{" +
                        "\"readOnly\":true," +
                        "\"capturedAt\":" + q(OffsetDateTime.now().toString()) + "," +
                        "\"schema\":" + schema + "," +
                        "\"summary\":" + summary + "," +
                        "\"configs\":" + configs + "," +
                        "\"nodeSummary\":" + nodes +
                        "}");
            }
        } catch (Exception error) {
            System.err.println("DB_PROBE_ERROR=" + error.getClass().getSimpleName() + ":" + error.getMessage());
            System.exit(2);
        }
    }
}

