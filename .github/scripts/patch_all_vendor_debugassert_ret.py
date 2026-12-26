from pathlib import Path

TARGETS = {'ScmDxeLA': 26932, 'TzDxeLA': 17916, 'QcomWDogDxe': 6520, 'ChipInfoDxe': 6600, 'PlatformInfoDxe': 5628, 'ProjectInfoDxe': 6348, 'HALIOMMUDxe': 19412, 'HWIODxe': 7628, 'CmdDbDxe': 5948, 'PwrUtilsDxe': 6112, 'RpmhDxe': 6620, 'VcsDxe': 9876, 'ICBDxe': 5516, 'SmemDxe': 5532, 'GpiDxe': 5856, 'I2CDxe': 5392, 'SPIDxe': 5392, 'SPMIDxe': 6112, 'TLMMDxe': 6068, 'FeatureEnablerDxe': 7260, 'ButtonsDxe': 8464, 'ChargerExDxe': 7008, 'IPCCDxe': 5528, 'GLinkDxe': 6288, 'PmicGlinkDxe': 16572, 'UsbPwrCtrlDxe': 5504, 'TsensDxe': 5552, 'DDRInfoDxe': 6056, 'XhciPciEmulationDxe': 11356, 'UsbMsdDxe': 17916, 'UsbDeviceDxe': 18244, 'UsbInitDxe': 7268, 'RngDxe': 6692, 'PILProxyDxe': 6760, 'SPSSDxe': 11084, 'ShmBridgeDxeLA': 5596, 'DALSYSDxe': 5632, 'UFSDxe': 24280, 'NpaDxe': 7048, 'ULogDxe': 13292, 'PmicDxeLa': 18148, 'SdccDxe': 20632, 'QcomChargerDxeLA': 22764, 'UsbfnDwc3Dxe': 49152, 'XhciDxe': 52632, 'UsbConfigDxe': 7044, 'UCDxe': 19492, 'EnvDxe': 22396}

root = Path("uefi-odin/Binaries/odin")
by_name = {f.stem: f for f in root.rglob("*.efi")}
patched = [] ; already = [] ; missing = []
for name, off in TARGETS.items():
    f = by_name.get(name)
    if f is None:
        missing.append(name); continue
    d = bytearray(f.read_bytes())
    if d[off:off+4] == bytes.fromhex("fd7bbda9"):
        d[off:off+4] = bytes.fromhex("c0035fd6")
        f.write_bytes(bytes(d)); patched.append(name)
    elif d[off:off+4] == bytes.fromhex("c0035fd6"):
        already.append(name)
    else:
        raise SystemExit("bad prologue for %s @%x: %s" % (name, off, d[off:off+4].hex()))
print("DebugAssert RET batch: patched=%d already=%d missing=%d" % (len(patched), len(already), len(missing)))
if missing: print("missing:", missing)
