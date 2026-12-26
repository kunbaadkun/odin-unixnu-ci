from pathlib import Path

p = Path("uefi-odin/Binaries/odin/QcomPkg/Drivers/EnvDxe/EnvDxe.efi")
d = bytearray(p.read_bytes())
# Disassembly showed the DebugAssert entry at virtual/file offset 0x577c.
# Qualcomm DebugLib's ASSERT_EFI_ERROR calls _ASSERT->DebugAssert unconditionally
# (its macro uses if(TRUE), so PcdDebugPropertyMask does not gate it) and
# DebugAssert always CpuDeadLoop/ResetShutdown.  Make DebugAssert return at once;
# ASSERT_EFI_ERROR has no dead loop after the call, so EnvDxe continues.
if d[0x577c:0x5780] == bytes.fromhex("c0035fd6"):
    print("EnvDxe DebugAssert already RET-patched")
elif d[0x577c:0x5780] == bytes.fromhex("fd7bbda9"):
    d[0x577c:0x5780] = bytes.fromhex("c0035fd6")
    p.write_bytes(bytes(d))
    print("EnvDxe DebugAssert @0x577c: STP prologue -> RET (asserts no longer CpuDeadLoop; ASSERT_EFI_ERROR continues)")
else:
    raise SystemExit("unexpected EnvDxe bytes @0x577c: " + d[0x577c:0x5780].hex())
