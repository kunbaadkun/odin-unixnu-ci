from pathlib import Path

p = Path("uefi-odin/Platforms/Xiaomi/odinPkg/Include/APRIORI.inc")
lines = p.read_text().splitlines(keepends=True)
env = next((i for i, l in enumerate(lines) if "QcomPkg/Drivers/EnvDxe/EnvDxe.inf" in l), None)
log = next((i for i, l in enumerate(lines) if "Drivers/OdinBringupLog/OdinBringupLog.inf" in l), None)
if env is None or log is None:
    raise SystemExit("EnvDxe/OdinBringupLog APRIORI entry not found: env=%r log=%r" % (env, log))
if env < log:
    line = lines.pop(log)
    lines.insert(env, line)
    p.write_text("".join(lines))
    print("moved OdinBringupLog APRIORI entry before EnvDxe (probe will run before assert)")
else:
    print("OdinBringupLog already before EnvDxe")
