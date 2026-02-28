import pathway as pw

def create_stream():
    table = pw.io.jsonlines.read(
        "bin_stream.jsonl",
        schema=pw.schema_from_types(
            bin_id=str,
            zone=str,
            fill_percentage=float,
            temperature=int,
            timestamp=str
        ),
        mode="streaming"
    )

    # Risk score
    table = table.with_columns(
        risk_score = (
            0.6 * (table.fill_percentage / 100.0) +
            0.4 * (table.temperature / 100.0)
        )
    )

    # Risk classification
    table = table.with_columns(
        risk_level = pw.if_else(
            table.risk_score > 0.75, "CRITICAL",
            pw.if_else(
                table.risk_score > 0.55, "HIGH",
                pw.if_else(
                    table.risk_score > 0.35, "MEDIUM",
                    "LOW"
                )
            )
        )
    )

    return table