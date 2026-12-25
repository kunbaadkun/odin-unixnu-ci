from pathlib import Path

p = Path("uefi-odin/Platforms/Xiaomi/odinPkg/Include/APRIORI.inc")
lines = p.read_text().splitlines(keepends=True)
env = next((i for i, l in enumerate(lines) if "QcomPkg/Drivers/EnvDxe/EnvDxe.inf" in l), None)
cpu = next((i for i, l in enumerate(lines) if "ArmPkg/Drivers/CpuDxe/CpuDxe.inf" in l), None)
if env is None or cpu is None:
    raise SystemExit("EnvDxe/CpuDxe APRIORI entry not found: env=%r cpu=%r" % (env, cpu))
if env < cpu:
    line = lines.pop(env)
    cpu -= 1
    lines.insert(cpu + 1, line)
    p.write_text("".join(lines))
    print("moved EnvDxe APRIORI entry after CpuDxe (CpuArchProtocol provider)")
else:
    print("EnvDxe already after CpuDxe")
