"""
Bernex Padel Court - AEOS Integration

Fetches booking data from the MatchPoint padel reservation system and
forwards visitor entries to the Nedap AEOS access control system via SOAP.

Configuration is loaded from environment variables.

Usage:
    export PADEL_API_URL="https://your-padel-server.com"
    export PADEL_API_KEY="your-api-key"
    export PADEL_USER_ID="Integrations"
    export PADEL_PASSWORD="your-password"
    export AEOS_SOAP_URL="https://your-aeos-server:8443/aeosws"
    python padel_integration.py
"""

import os
import sys
import logging

import requests

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Configuration from environment variables
# ---------------------------------------------------------------------------

PADEL_API_URL = os.getenv("PADEL_API_URL", "")
PADEL_API_KEY = os.getenv("PADEL_API_KEY", "")
PADEL_USER_ID = os.getenv("PADEL_USER_ID", "Integrations")
PADEL_PASSWORD = os.getenv("PADEL_PASSWORD", "")
AEOS_SOAP_URL = os.getenv("AEOS_SOAP_URL", "")


def fetch_bookings() -> dict:
    """Retrieve current bookings from the MatchPoint API."""
    if not all([PADEL_API_URL, PADEL_API_KEY, PADEL_PASSWORD]):
        logger.error("Padel API credentials not configured. Set environment variables.")
        sys.exit(1)

    headers = {
        "ApiKey": PADEL_API_KEY,
        "iUserId": PADEL_USER_ID,
        "Pass": PADEL_PASSWORD,
    }
    response = requests.get(PADEL_API_URL, headers=headers)
    response.raise_for_status()
    logger.info("Fetched %d bytes from MatchPoint API", len(response.content))
    return response.json()


def build_visitor_soap(visitor: dict) -> str:
    """Build a SOAP VisitorAdd XML envelope for AEOS."""
    return f"""<soapenv:Envelope xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/"
                           xmlns:sch="http://www.nedap.com/aeosws/schema">
  <soapenv:Header/>
  <soapenv:Body>
    <sch:VisitorAdd>
      <sch:CarrierType>2</sch:CarrierType>
      <sch:ArrivalDateTime>{visitor.get("ArrivalDateTime", "")}</sch:ArrivalDateTime>
      <sch:LeaveDateTime>{visitor.get("LeaveDateTime", "")}</sch:LeaveDateTime>
      <sch:Name>{visitor.get("Name", "")}</sch:Name>
      <sch:PersonnelNo>{visitor.get("PersonnelNo", "")}</sch:PersonnelNo>
      <sch:Email>{visitor.get("Email", "")}</sch:Email>
    </sch:VisitorAdd>
  </soapenv:Body>
</soapenv:Envelope>"""


def send_to_aeos(visitor: dict) -> None:
    """Send a visitor record to AEOS via SOAP."""
    if not AEOS_SOAP_URL:
        logger.error("AEOS_SOAP_URL not configured.")
        return

    xml_payload = build_visitor_soap(visitor)
    headers = {"Content-Type": "text/xml"}
    response = requests.post(AEOS_SOAP_URL, headers=headers, data=xml_payload)
    logger.info("AEOS response: %d %s", response.status_code, response.reason)


def main():
    """Fetch bookings and push visitors to AEOS."""
    data = fetch_bookings()

    # Process booking data (adapt to actual MatchPoint API response structure)
    if isinstance(data, list):
        for booking in data:
            send_to_aeos(booking)
    else:
        logger.warning("Unexpected API response format: %s", type(data).__name__)


if __name__ == "__main__":
    main()
