"""只获取 LocoMuJoCo 锁定版本的 H1 XML、公共场景和网格。"""

import hashlib
import os
import subprocess
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import quote


REVISION = "1aeea8b21cb160ff9f24d9ee8198661c9591f245"
SOURCE = f"https://raw.githubusercontent.com/robfiras/loco-mujoco-models/{REVISION}/loco_mujoco_models"
ROOT = Path(os.environ["EW_ROOT"]) / "assets/P024"
RUN = Path(os.environ["EW_RUN_DIR"])


def install(relative):
    """获取固定 Git 提交中的相对路径，并输出本地内容校验和。"""
    assert not relative.is_absolute() and ".." not in relative.parts
    target = ROOT / "models" / relative
    scratch = RUN / "downloads" / relative
    if not target.is_file() or not target.stat().st_size:
        scratch.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(
            ["curl", "-fsSL", "--retry", "2", "--max-time", "75",
             f"{SOURCE}/{quote(relative.as_posix())}", "-o", str(scratch)],
            check=True,
        )
        assert scratch.stat().st_size > 0
        target.parent.mkdir(parents=True, exist_ok=True)
        scratch.replace(target)
    return f"{hashlib.sha256(target.read_bytes()).hexdigest()}  {target.relative_to(ROOT)}"


def main():
    """从 H1 模型的 XML 读取网格路径并保存全部资产摘要。"""
    h1_source = Path("unitree_h1/h1.xml")
    verified = [install(h1_source)]
    model = ET.parse(ROOT / "models" / h1_source)
    meshes = [Path("unitree_h1/assets") / node.attrib["file"] for node in model.findall(".//mesh[@file]")]
    assert len(meshes) == 21
    samples = [Path("common/scene.xml"), Path("common/mimic_sites.xml"), *meshes]
    with ThreadPoolExecutor(max_workers=4) as pool:
        verified.extend(pool.map(install, samples))
    (RUN / "models.sha256").write_text("\n".join(verified) + "\n")
    print(f"revision={REVISION} model_files={len(verified)}")


if __name__ == "__main__":
    main()
