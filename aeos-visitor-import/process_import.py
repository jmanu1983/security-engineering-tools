"""
AEOS Visitor Import Processor

Reads a visitor list CSV and produces an AEOS-compatible import file
using function 9 (person upsert) with carrier type 5 (visitor).

Usage:
    python process_import.py [--input list.csv] [--output aeos_import_visitors.csv]
"""

import argparse
import csv
import logging
import sys
from datetime import datetime

import pandas as pd

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)

# Full AEOS import table columns
AEOS_COLUMNS = [
    "id", "import_function", "carriertype", "lastname", "initials", "middlename",
    "gender", "title", "personnelnr", "departmentname", "company", "identification",
    "weight", "licensenumber", "carnumber", "owner_personnelnr", "unit", "phonenumber",
    "arrivaldatetime", "leavedatetime", "contactperson_personnelnr", "freefieldid",
    "freefielddata", "vendor_code", "picture_file", "badgetype", "badgenumber", "blocked",
    "temporarybadgetype", "temporarybadgenumber", "verifiertype", "verifierid",
    "accessduringholidays", "template", "entrancename", "entrancegroupname",
    "datetimeschedulename", "validfrom", "validto", "disabled", "countgroup",
    "presencetime", "nrmovements", "canbeappperson", "carriergroup",
    "mobilephonenumber", "email", "canbeguard", "language", "username", "isreadonly",
    "status", "timestamp", "errorcode", "isactive", "externalbadgenumber",
    "blockreason", "violaton", "violatontype", "description", "carrierproperty",
    "viewlog", "osssoupdateinterval", "externalreference", "toggle", "extendedunlock",
    "foureyesenabled", "approver_personnelnr", "approver_type",
]


def process_import(input_file: str, output_file: str) -> None:
    """
    Read source CSV and generate AEOS import file (function 9).

    Args:
        input_file: Path to source CSV with accredited visitors.
        output_file: Path for the AEOS import output.
    """
    logger.info("Reading source file: %s", input_file)
    source_df = pd.read_csv(input_file, encoding="windows-1252", sep=";")
    logger.info("Source rows: %d", len(source_df))

    # Build the AEOS import DataFrame
    result_df = pd.DataFrame(columns=AEOS_COLUMNS)
    result_df["import_function"] = "9"
    result_df["carriertype"] = "5"
    result_df["disabled"] = "0"

    # Map source columns (adapt column names to your CSV)
    col_map = {
        "personnelnr": "Personnelnr",
        "lastname": "Lastname",
        "initials": "Initials",
        "arrivaldatetime": "Response",
        "leavedatetime": "Echeance",
        "company": "Company",
    }

    for aeos_col, source_col in col_map.items():
        if source_col in source_df.columns:
            result_df[aeos_col] = source_df[source_col]

    result_df.fillna("", inplace=True)
    result_df.to_csv(output_file, index=False, sep=",")
    logger.info("AEOS import file written: %s (%d rows)", output_file, len(result_df))


def main():
    parser = argparse.ArgumentParser(description="Generate AEOS visitor import file.")
    parser.add_argument("--input", default="list.csv", help="Source CSV (default: list.csv)")
    parser.add_argument("--output", default="aeos_import_visitors.csv", help="Output file (default: aeos_import_visitors.csv)")
    args = parser.parse_args()

    process_import(args.input, args.output)


if __name__ == "__main__":
    main()
