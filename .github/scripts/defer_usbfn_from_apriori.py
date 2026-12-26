import re
from pathlib import Path

p = Path("uefi-odin/Platforms/Xiaomi/odinPkg/Include/APRIORI.inc")
s = p.read_text()
pat = re.compile(r"(?m)^[ \t]*INF[ \t]+Binaries/odin/QcomPkg/Drivers/UsbfnDwc3Dxe/UsbfnDwc3Dxe\.inf[ \t]*$")
s2, n = pat.subn("  # [diag] UsbfnDwc3Dxe deferred out of APRIORI after next silent stop", s)
if n:
    p.write_text(s2)
    print("UsbfnDwc3Dxe removed from APRIORI (still in FV, deferred dispatch)")
elif "UsbfnDwc3Dxe deferred out of APRIORI" in s:
    print("UsbfnDwc3Dxe already removed from APRIORI")
else:
    raise SystemExit("UsbfnDwc3Dxe APRIORI line not found")
