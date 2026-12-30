"""验收 ESP32-P4 官方诊断构建的架构、配置和产物。"""

import hashlib
import json
import os
import struct
import sys
from pathlib import Path


def verify_config(source):
    """校验编译后生效的无无线、可移植诊断选项。"""
    config = set((source / "sdkconfig").read_text().splitlines())
    expected = {
        'CONFIG_IDF_TARGET="esp32p4"',
        "CONFIG_TRANSPORT_NONE=y",
        "CONFIG_TARGET_PORTABLE_SAFE=y",
        "CONFIG_PARTITION_TABLE_OFFSET=0x10000",
    }
    radio = {
        "CONFIG_TRANSPORT_NATIVE_WIFI=y",
        "CONFIG_TRANSPORT_REMOTE_WIFI=y",
        "CONFIG_ESPNOW_CONTROL=y",
    }
    missing = sorted(expected - config)
    radio_enabled = sorted(radio & config)
    if missing or radio_enabled:
        raise SystemExit(f"缺少诊断配置 {missing}，启用的无线配置 {radio_enabled}")
    return sorted(expected)


def firmware_files(build):
    """验证已链接 RISC-V ELF 和生成的应用、引导、分区二进制。"""
    elf = build / "ESPDrone.elf"
    header = elf.read_bytes()[:20]
    assert header[:6] == b"\x7fELF\x01\x01" and struct.unpack_from("<H", header, 18)[0] == 243
    files = [elf, build / "ESPDrone.bin", build / "bootloader/bootloader.bin",
             build / "partition_table/partition-table.bin", build / "flasher_args.json"]
    assert files[1].read_bytes()[0] == 0xE9 and files[2].read_bytes()[0] == 0xE9
    return files


if __name__ == "__main__":
    source, build = map(Path, sys.argv[1:])
    settings = verify_config(source)
    files = firmware_files(build)
    image = json.loads((build / "flasher_args.json").read_text())
    assert int(image["partition-table"]["offset"], 0) == 0x10000
    assert image["extra_esptool_args"]["chip"] == "esp32p4"
    result = {"chip": "esp32p4", "elf_machine": "RISC-V", "settings": settings,
              "partition_offset": image["partition-table"]["offset"],
              "files": {str(path.relative_to(build)): {"bytes": path.stat().st_size,
                        "sha256": hashlib.sha256(path.read_bytes()).hexdigest()} for path in files}}
    run = Path(os.environ["EW_RUN_DIR"])
    (run / "firmware.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result))
