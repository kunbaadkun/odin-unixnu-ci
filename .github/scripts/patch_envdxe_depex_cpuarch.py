from pathlib import Path

p = Path("uefi-odin/Binaries/odin/QcomPkg/Drivers/EnvDxe/EnvDxe.depex")
want = bytes.fromhex("02b1ccba26426fd411bce70080c73c888108")
s = p.read_bytes()
if s == want:
    print("EnvDxe depex already requires gEfiCpuArchProtocolGuid")
elif s == b"\x06\x08":
    p.write_bytes(want)
    print("EnvDxe depex: TRUE -> PUSH(gEfiCpuArchProtocolGuid) END")
else:
    raise SystemExit("unexpected EnvDxe.depex bytes: %s" % s.hex())
