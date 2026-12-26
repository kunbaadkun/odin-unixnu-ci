import re
from pathlib import Path

p = Path("uefi-odin/Platforms/Xiaomi/odinPkg/Include/APRIORI.inc")
s = p.read_text()
pat = re.compile(r"(?m)^[ \t]*INF[ \t]+Binaries/odin/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe\.inf[ \t]*$")
s2, n = pat.subn("  # [diag] XhciPciEmulationDxe deferred out of APRIORI after next silent stop", s)
if n:
    p.write_text(s2)
    print("XhciPciEmulationDxe removed from APRIORI (still in FV, deferred dispatch)")
elif "XhciPciEmulationDxe deferred out of APRIORI" in s:
    print("XhciPciEmulationDxe already removed from APRIORI")
else:
    raise SystemExit("XhciPciEmulationDxe APRIORI line not found")
