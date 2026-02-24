import json
import csv
import io


def format_table(results: list[dict]) -> str:
    """Format results as a human-readable table."""
    if not results:
        return "No results."

    lines = []
    for r in results:
        lines.append("-" * 40)
        lines.append(f"Phone:          {r.get('phone_number', 'N/A')}")
        lines.append(f"Valid:           {'Yes' if r.get('valid') else 'No'}")
        if not r.get("valid"):
            lines.append(f"Error:           {r.get('error', 'Invalid number')}")
        else:
            lines.append(f"Country:         {r.get('country_code', 'N/A')}")
            lines.append(f"National Format: {r.get('national_format', 'N/A')}")
            lines.append(f"Line Type:       {r.get('line_type', 'N/A')}")
            lines.append(f"Carrier:         {r.get('carrier', 'N/A')}")
            if "ported" in r:
                lines.append(f"Ported:          {'Yes' if r['ported'] else 'No'}")
    lines.append("-" * 40)
    return "\n".join(lines)


def format_json(results: list[dict]) -> str:
    """Format results as pretty-printed JSON."""
    return json.dumps(results, indent=2)


def format_csv(results: list[dict]) -> str:
    """Format results as CSV string."""
    if not results:
        return ""

    fieldnames = list(results[0].keys())
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=fieldnames, extrasaction="ignore")
    writer.writeheader()
    writer.writerows(results)
    return output.getvalue()
