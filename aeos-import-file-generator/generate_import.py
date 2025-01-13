"""
AEOS Import File Generator

Reads a list of accredited persons from a source CSV and generates a
properly formatted AEOS import file (CSV) compatible with the Nedap AEOS
bulk import interface.

Usage:
    python generate_import.py [--input list.csv] [--output aeos_import.csv]
"""

import argparse
import csv
import logging
import sys
from datetime import datetime

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)

# Full column list based on the AEOS `import` table structure
AEOS_COLUMNS = [
    "import_function", "carriertype", "lastname", "initials", "middlename",
    "gender", "title", "personnelnr", "departmentname", "company",
    "identification", "weight", "licensenumber", "carnumber",
    "owner_personnelnr", "unit", "phonenumber", "arrivaldatetime",
    "leavedatetime", "contactperson_personnelnr", "freefieldid",
    "freefielddata", "vendor_code", "picture_file", "badgetype",
    "badgenumber", "blocked", "temporarybadgetype", "temporarybadgenumber",
    "verifiertype", "verifierid", "accessduringholidays", "template",
    "entrancename", "entrancegroupname", "datetimeschedulename",
    "validfrom", "validto", "disabled", "countgroup", "presencetime",
    "nrmovements", "canbeappperson", "carriergroup", "mobilephonenumber",
    "email", "canbeguard", "language", "username", "isreadonly", "isactive",
    "externalbadgenumber", "blockreason", "violaton", "violatontype",
    "description", "carrierproperty", "viewlog", "osssoupdateinterval",
    "toggle", "extendedunlock", "foureyesenabled", "approver_personnelnr",
    "approver_type",
]


def parse_date(raw: str) -> str:
    """Try to parse a date string into dd/MM/yyyy format."""
    if not raw or not raw.strip():
        return ""
    for fmt in ("%d/%m/%Y %H:%M:%S", "%d/%m/%Y", "%Y-%m-%d", "%d.%m.%Y"):
        try:
            return datetime.strptime(raw.strip().split()[0], fmt).strftime("%d/%m/%Y")
        except ValueError:
            continue
    logger.warning("Could not parse date: %s", raw)
    return ""


def generate_import_file(input_path: str, output_path: str, badge_start: int = 1029):
    """
    Read source CSV and generate an AEOS-compatible import file.

    Args:
        input_path: Path to the source CSV (semicolon-delimited, Windows-1252).
        output_path: Path for the generated AEOS import CSV.
        badge_start: First badge number to assign.
    """
    current_badge = badge_start
    processed = 0
    skipped = 0

    with open(input_path, "r", encoding="windows-1252") as infile, \
         open(output_path, "w", newline="", encoding="utf-8") as outfile:

        reader = csv.reader(infile, delimiter=";")
        writer = csv.writer(outfile)
        writer.writerow(AEOS_COLUMNS)

        for row_num, row in enumerate(reader, 1):
            if row_num == 1:  # skip header
                continue
            if len(row) < 8:
                continue

            nom = row[0].strip()
            prenom = row[1].strip()
            personnel_nr = row[2].strip()
            date_debut = row[3].strip()
            date_fin = row[4].strip()
            badge = row[6].strip()
            profil = row[7].strip()

            # Skip persons who already have a badge
            if badge:
                skipped += 1
                continue

            valid_from = parse_date(date_debut)
            valid_to = parse_date(date_fin)

            import_row = [""] * len(AEOS_COLUMNS)
            import_row[AEOS_COLUMNS.index("import_function")] = "15"
            import_row[AEOS_COLUMNS.index("carriertype")] = "5"
            import_row[AEOS_COLUMNS.index("lastname")] = nom
            import_row[AEOS_COLUMNS.index("initials")] = prenom[:1] if prenom else ""
            import_row[AEOS_COLUMNS.index("personnelnr")] = personnel_nr
            import_row[AEOS_COLUMNS.index("departmentname")] = profil
            import_row[AEOS_COLUMNS.index("badgetype")] = "01 Desfire"
            import_row[AEOS_COLUMNS.index("badgenumber")] = str(current_badge)
            import_row[AEOS_COLUMNS.index("blocked")] = "0"
            import_row[AEOS_COLUMNS.index("accessduringholidays")] = "0"
            import_row[AEOS_COLUMNS.index("validfrom")] = valid_from
            import_row[AEOS_COLUMNS.index("validto")] = valid_to
            import_row[AEOS_COLUMNS.index("disabled")] = "0"
            import_row[AEOS_COLUMNS.index("isactive")] = "1"
            import_row[AEOS_COLUMNS.index("description")] = f"Visitor - {profil}"

            writer.writerow(import_row)
            processed += 1
            current_badge += 1

    logger.info("Processing complete.")
    logger.info("  Output file   : %s", output_path)
    logger.info("  Processed     : %d", processed)
    logger.info("  Skipped       : %d (already had a badge)", skipped)
    logger.info("  Badge range   : %d - %d", badge_start, current_badge - 1)


def main():
    parser = argparse.ArgumentParser(description="Generate AEOS import file from accreditation list.")
    parser.add_argument("--input", default="list.csv", help="Source CSV file (default: list.csv)")
    parser.add_argument("--output", default="aeos_import.csv", help="Output AEOS import file (default: aeos_import.csv)")
    parser.add_argument("--badge-start", type=int, default=1029, help="First badge number (default: 1029)")
    args = parser.parse_args()

    generate_import_file(args.input, args.output, args.badge_start)


if __name__ == "__main__":
    main()
