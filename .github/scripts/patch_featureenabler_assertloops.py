from pathlib import Path

p = Path("uefi-odin/Binaries/odin/QcomPkg/Drivers/FeatureEnablerDxe/FeatureEnablerDxe.efi")
d = bytearray(p.read_bytes())
# These are the 11 "b ." while(1) loops that follow BL DebugAssert in plain ASSERT() macros.
# With DebugAssert already RET-patched, failing plain ASSERT falls into these loops.
# Replace each self-branch with AArch64 NOP so it falls through to the continuation code.
LOOPS = [0x1c54,0x1d78,0x1dd0,0x1dec,0x1e08,0x1ea8,0x1ec4,0x1f78,0x1fe4,0x20bc,0x20d8]
for a in LOOPS:
    if d[a:a+4] == bytes.fromhex("14000000"):
        d[a:a+4] = bytes.fromhex("1f2003d5")
    elif d[a:a+4] == bytes.fromhex("1f2003d5"):
        pass
    else:
        raise SystemExit("bad loop bytes at %x: %s" % (a, d[a:a+4].hex()))
p.write_bytes(bytes(d))
print("FeatureEnablerDxe: patched %d ASSERT while(1) branches -> NOP" % len(LOOPS))
