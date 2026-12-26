import re
from pathlib import Path

p = Path("uefi-odin/Platforms/Xiaomi/odinPkg/Include/APRIORI.inc")
s = p.read_text()
pat = re.compile(r"(?m)^[ \t]*INF[ \t]+Binaries/odin/QcomPkg/Drivers/FeatureEnablerDxe/FeatureEnablerDxe\.inf[ \t]*$")
s2, n = pat.subn("  # [diag] FeatureEnablerDxe deferred out of APRIORI: its entry hangs silently after load", s)
if n:
    p.write_text(s2)
    print("FeatureEnablerDxe removed from APRIORI (still in FV, will be dispatched later by DXE dispatcher)")
elif "deferred out of APRIORI" in s:
    print("FeatureEnablerDxe already removed from APRIORI")
else:
    raise SystemExit("FeatureEnablerDxe APRIORI line not found")
