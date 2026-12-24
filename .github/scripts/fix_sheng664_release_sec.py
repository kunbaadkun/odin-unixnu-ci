from pathlib import Path

p = Path("uefi-odin/Silicon/Silicium/SiliciumPkg/Sec/Sec.c")
s = p.read_text()
needle = "  BaseDebugLibSerialPortConstructor ();\n"
guard = "#ifndef MDEPKG_NDEBUG\n" + needle + "#endif\n"
if guard in s:
    print("sheng664 SEC release guard already present")
elif s.count(needle) == 1:
    p.write_text(s.replace(needle, guard, 1))
    print("guarded BaseDebugLibSerialPortConstructor for RELEASE")
else:
    raise SystemExit("unexpected Sec.c constructor count: %d" % s.count(needle))
