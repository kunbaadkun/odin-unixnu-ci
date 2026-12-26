from pathlib import Path

p = Path("uefi-odin/Platforms/Xiaomi/odinPkg/Drivers/OdinBringupLog/OdinBringupLog.c")
s = p.read_text()
if "ODINPROBE" in s:
    print("OdinBringupLog CPU probe already present")
else:
    anchor = "  EFI_EVENT  Event;\n"
    if anchor not in s:
        raise SystemExit("OdinBringupLog Entry anchor not found")
    probe = (
        "  EFI_EVENT  Event;\n"
        "  VOID        *Probe = NULL;\n"
        "  EFI_STATUS  ProbeStatus;\n"
        "  EFI_GUID    ProbeCpuArchGuid = { 0x26BACCB1, 0x6F42, 0x11D4, { 0xBC, 0xE7, 0x00, 0x80, 0xC7, 0x3C, 0x88, 0x81 } };\n"
        "  ProbeStatus = gBS->LocateProtocol (&ProbeCpuArchGuid, NULL, &Probe);\n"
        "  DEBUG ((DEBUG_ERROR, \"ODINPROBE CpuArch=%r ptr=%p\\n\", ProbeStatus, Probe));\n"
        "  if (ProbeStatus == EFI_SUCCESS) {\n"
        "    gRT->ResetSystem (EfiResetCold, EFI_SUCCESS, 0, NULL);\n"
        "  }\n"
    )
    p.write_text(s.replace(anchor, probe, 1))
    print("inserted OdinBringupLog probe: LocateProtocol(CpuArch) SUCCESS -> immediate ResetSystem (timing-encoded result)")
