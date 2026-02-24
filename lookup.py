#!/usr/bin/env python3
"""
phone-number-lookup
Validate and look up carrier/line-type metadata for phone numbers.
"""

import os
import sys
import json
import argparse
import requests
import phonenumbers
from phonenumbers import geocoder, carrier, number_type, PhoneNumberType
from dotenv import load_dotenv
from formatter import format_table, format_json, format_csv
from batch import process_batch

load_dotenv()

TELNYX_API_KEY = os.getenv("TELNYX_API_KEY")


LINE_TYPE_MAP = {
    PhoneNumberType.MOBILE: "mobile",
    PhoneNumberType.FIXED_LINE: "landline",
    PhoneNumberType.FIXED_LINE_OR_MOBILE: "landline_or_mobile",
    PhoneNumberType.TOLL_FREE: "toll_free",
    PhoneNumberType.VOIP: "voip",
    PhoneNumberType.UNKNOWN: "unknown",
}


def parse_number(raw: str) -> phonenumbers.PhoneNumber | None:
    """Parse a raw phone number string into a PhoneNumber object."""
    try:
        return phonenumbers.parse(raw, None)
    except phonenumbers.NumberParseException:
        try:
            return phonenumbers.parse(raw, "US")
        except phonenumbers.NumberParseException:
            return None


def lookup_number(raw: str) -> dict:
    """
    Look up metadata for a single phone number.

    Args:
        raw: Phone number string in any format

    Returns:
        dict with keys: phone_number, valid, country_code,
                        national_format, line_type, carrier
    """
    parsed = parse_number(raw)

    if not parsed:
        return {
            "phone_number": raw,
            "valid": False,
            "error": "Could not parse number",
        }

    is_valid = phonenumbers.is_valid_number(parsed)
    e164 = phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.E164)
    national = phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.NATIONAL)
    country = phonenumbers.region_code_for_number(parsed)
    ntype = number_type(parsed)
    line = LINE_TYPE_MAP.get(ntype, "unknown")
    carrier_name = carrier.name_for_number(parsed, "en") or "Unknown"

    result = {
        "phone_number": e164,
        "valid": is_valid,
        "country_code": country,
        "national_format": national,
        "line_type": line,
        "carrier": carrier_name,
    }

    # Enrich with Telnyx Number Lookup if API key is available
    if TELNYX_API_KEY and is_valid:
        result = _enrich_with_telnyx(e164, result)

    return result


def _enrich_with_telnyx(e164: str, base: dict) -> dict:
    """Call Telnyx Number Lookup API to enrich carrier data."""
    url = f"https://api.telnyx.com/v2/number_lookup/{e164}"
    headers = {"Authorization": f"Bearer {TELNYX_API_KEY}"}
    try:
        resp = requests.get(url, headers=headers, timeout=5)
        if resp.status_code == 200:
            data = resp.json().get("data", {})
            base["carrier"] = data.get("carrier", {}).get("name", base["carrier"])
            base["line_type"] = data.get("line_type", base["line_type"])
            base["ported"] = data.get("ported", False)
    except requests.RequestException:
        pass
    return base


def main():
    parser = argparse.ArgumentParser(
        description="Look up phone number metadata"
    )
    parser.add_argument("number", nargs="?", help="Phone number to look up")
    parser.add_argument("--batch", metavar="FILE", help="CSV file with phone_number column")
    parser.add_argument(
        "--output",
        metavar="FILE",
        help="Output file (.json or .csv); prints to stdout if omitted",
    )
    parser.add_argument(
        "--format",
        choices=["table", "json", "csv"],
        default="table",
        help="Output format (default: table)",
    )
    args = parser.parse_args()

    if args.batch:
        results = process_batch(args.batch, lookup_number)
    elif args.number:
        results = [lookup_number(args.number)]
    else:
        parser.print_help()
        sys.exit(1)

    if args.format == "json":
        output = format_json(results)
    elif args.format == "csv":
        output = format_csv(results)
    else:
        output = format_table(results)

    if args.output:
        with open(args.output, "w") as f:
            f.write(output)
        print(f"Results written to {args.output}")
    else:
        print(output)


if __name__ == "__main__":
    main()
