from pathlib import Path

p = Path("uefi-odin/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc")
s = p.read_text()
old = "gEfiMdePkgTokenSpaceGuid.PcdDebugPropertyMask|0x2F"
new = "gEfiMdePkgTokenSpaceGuid.PcdDebugPropertyMask|0x02"
if s.count(old) == 1:
    p.write_text(s.replace(old, new, 1))
    print("DEBUG PcdDebugPropertyMask: 0x2F -> 0x02 (DEBUG print ON, DEBUG_ASSERT OFF)")
elif s.count(new) == 1:
    print("DEBUG PcdDebugPropertyMask already 0x02")
else:
    raise SystemExit("unexpected PcdDebugPropertyMask count old=%d new=%d" % (s.count(old), s.count(new)))
