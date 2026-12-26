import re
from pathlib import Path

p = Path("uefi-odin/Platforms/Xiaomi/odinPkg/Include/APRIORI.inc")
s = p.read_text()
pat = re.compile(r"(?m)^[ \t]*INF[ \t]+Binaries/odin/QcomPkg/Drivers/QcomChargerDxe/QcomChargerDxeLA\.inf[ \t]*$")
s2, n = pat.subn("  # [diag] QcomChargerDxeLA deferred out of APRIORI: ChargerLibCommon_Init hangs (no Successfully initialized log)", s)
if n:
    p.write_text(s2)
    print("QcomChargerDxeLA removed from APRIORI (still in FV, deferred dispatch)")
elif "QcomChargerDxeLA deferred out of APRIORI" in s:
    print("QcomChargerDxeLA already removed from APRIORI")
else:
    raise SystemExit("QcomChargerDxeLA APRIORI line not found")
