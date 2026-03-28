#!/usr/bin/env python3
"""mac_format - Format MAC addresses and identify OUI."""
import sys, re
OUI = {"00:00:5E":"IANA","00:1A:11":"Google","00:50:56":"VMware","08:00:27":"VirtualBox",
       "DC:A6:32":"Raspberry Pi","3C:22:FB":"Apple","F8:FF:C2":"Apple","A4:83:E7":"Apple",
       "00:0C:29":"VMware","52:54:00":"QEMU","00:15:5D":"Hyper-V","00:1C:42":"Parallels"}
def normalize(mac):
    raw = re.sub(r"[^0-9a-fA-F]","",mac)
    if len(raw) != 12: raise ValueError(f"Invalid MAC: {mac}")
    return raw.upper()
def fmt(mac, sep=":"):
    raw = normalize(mac)
    if sep == ":": return ":".join(raw[i:i+2] for i in range(0,12,2))
    if sep == "-": return "-".join(raw[i:i+2] for i in range(0,12,2))
    if sep == ".": return ".".join(raw[i:i+4] for i in range(0,12,4))
    return raw
def vendor(mac):
    raw = normalize(mac); oui = ":".join(raw[i:i+2] for i in range(0,6,2))
    return OUI.get(oui, "Unknown")
if __name__ == "__main__":
    if len(sys.argv) < 2: print("Usage: mac_format.py <MAC> [format: colon|dash|dot|bare]"); sys.exit(1)
    mac = sys.argv[1]; style = sys.argv[2] if len(sys.argv) > 2 else "colon"
    seps = {"colon":":","dash":"-","dot":".","bare":""}
    print(f"Formatted: {fmt(mac, seps.get(style,':'))}"); print(f"Vendor: {vendor(mac)}")
