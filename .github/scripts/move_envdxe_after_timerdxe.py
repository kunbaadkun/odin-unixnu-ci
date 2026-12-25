from pathlib import Path

p = Path("uefi-odin/Platforms/Xiaomi/odinPkg/Include/APRIORI.inc")
lines = p.read_text().splitlines(keepends=True)
env = next((i for i, l in enumerate(lines) if "QcomPkg/Drivers/EnvDxe/EnvDxe.inf" in l), None)
timer = next((i for i, l in enumerate(lines) if "ArmPkg/Drivers/TimerDxe/TimerDxe.inf" in l), None)
if env is None or timer is None:
    raise SystemExit("EnvDxe/TimerDxe APRIORI entry not found: env=%r timer=%r" % (env, timer))
if env < timer:
    line = lines.pop(env)
    timer -= 1
    lines.insert(timer + 1, line)
    p.write_text("".join(lines))
    print("moved EnvDxe APRIORI entry after TimerDxe (ArmGic, Metronome, Timer protocols present)")
else:
    print("EnvDxe already after TimerDxe")
