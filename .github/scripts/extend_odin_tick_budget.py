from pathlib import Path
p = Path("uefi-odin/Platforms/Xiaomi/odinPkg/Drivers/OdinBringupLog/OdinBringupLog.c")
s = p.read_text()
old = "#define ODIN_TICK_BUDGET 40"
new = "#define ODIN_TICK_BUDGET 600"
if old in s:
    p.write_text(s.replace(old, new, 1))
    print("OdinBringupLog ODIN_TICK_BUDGET 40 -> 600")
elif new in s:
    print("ODIN_TICK_BUDGET already 600")
else:
    raise SystemExit("ODIN_TICK_BUDGET definition not found")
