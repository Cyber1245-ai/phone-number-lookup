# phone-number-lookup

A Python command-line tool and library for looking up phone number metadata — including carrier, line type (mobile/landline/VoIP), country, and region — using the Telnyx Number Lookup API and the `phonenumbers` library.

## Features

- Validate and parse phone numbers in any format
- Detect line type: mobile, landline, VoIP, toll-free, unknown
- Look up carrier name and country of origin
- Batch lookup from a CSV file
- Export results to JSON or CSV
- Simple CLI and importable Python module

## Requirements

- Python 3.9+
- A [Telnyx](https://telnyx.com) account with Number Lookup enabled
- `pip install -r requirements.txt`

## Installation

```bash
git clone https://github.com/Cyber1245-ai/phone-number-lookup.git
cd phone-number-lookup
pip install -r requirements.txt
cp .env.example .env
# Add your Telnyx API key to .env
```

## Usage

### Single number lookup

```bash
python lookup.py +12025551234
```

Output:
```
Phone:      +12025551234
Valid:       Yes
Country:     US
Line Type:   mobile
Carrier:     T-Mobile
```

### Batch lookup from CSV

```bash
python lookup.py --batch numbers.csv --output results.json
```

The input CSV should have a column named `phone_number`.

### Use as a module

```python
from lookup import lookup_number

result = lookup_number("+12025551234")
print(result["carrier"])   # T-Mobile
print(result["line_type"]) # mobile
```

## Project Structure

```
phone-number-lookup/
├── lookup.py           # Core lookup logic + CLI entry point
├── batch.py            # Batch processing from CSV
├── formatter.py        # Output formatting (JSON, CSV, table)
├── requirements.txt
├── .env.example
├── .gitignore
├── LICENSE
└── README.md
```

## Output Fields

| Field | Description |
|---|---|
| `phone_number` | Normalized E.164 number |
| `valid` | Whether the number is valid |
| `country_code` | ISO 3166-1 alpha-2 country code |
| `national_format` | Human-readable local format |
| `line_type` | `mobile`, `landline`, `voip`, `toll_free`, `unknown` |
| `carrier` | Carrier name (if available) |

## License

MIT License. See [LICENSE](LICENSE) for details.
