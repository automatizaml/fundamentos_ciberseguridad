"""Detector de marcador inocuo, deliberadamente no emula motor Suricata."""
from pcap_aula import MARKER
def match(payload):
    return MARKER in payload
