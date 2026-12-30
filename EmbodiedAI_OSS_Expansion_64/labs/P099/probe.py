"""读取 Genesis 1.7.0 固定运行前置条件及当前已安装版本。"""

from importlib import metadata
import json
from os import environ
from pathlib import Path
import sys


def package_versions(names):
    """返回包版本，保留当前前缀缺失的依赖项。"""
    result = {}
    for name in names:
        try:
            result[name] = metadata.version(name)
        except metadata.PackageNotFoundError:
            result[name] = None
    return result


def locked_packages():
    """核对固定源码路径所需的 CPU 发行依赖。"""
    lock = Path(__file__).with_name("runtime-wheels.lock")
    expected = dict(line.split("==", 1) for line in lock.read_text().splitlines())
    installed = package_versions(expected)
    differences = [name for name, version in expected.items() if installed[name] != version]
    if differences:
        raise SystemExit(f"运行依赖版本不符，{', '.join(differences)}")
    return installed


def main():
    """检查依赖，并在通过时记录实际导入的 Genesis 源路径。"""
    versions = package_versions(("genesis-world", "quadrants", "pydantic", "trimesh", "torch"))
    print(json.dumps({"python": sys.version.split()[0], "packages": versions}, indent=2))
    if environ.get("P099_SOURCE_DIR"):
        versions.pop("genesis-world")
    if any(version is None for version in versions.values()) or versions["quadrants"] != "1.6.0":
        raise SystemExit("当前 Python 前缀缺少 Genesis 1.7.0 的包或基础运行依赖")
    import genesis
    assert genesis.__version__ == "1.7.0"
    result = {"genesis": genesis.__version__, "module": genesis.__file__}
    if environ.get("P099_SOURCE_DIR"):
        packages = locked_packages()
        result["verified_wheel_pins"] = len(packages)
        packages.update(package_versions(("torch", "numpy", "Pillow", "psutil")))
        path = Path(environ["EW_RUN_DIR"]) / "package-versions.json"
        path.write_text(json.dumps(packages, indent=2) + "\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
