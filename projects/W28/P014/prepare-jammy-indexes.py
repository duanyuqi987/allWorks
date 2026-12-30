from hashlib import sha256
from pathlib import Path
import os
import shutil
import subprocess


def stage_index(source, distro, output):
    prefix = Path("/var/lib/apt/lists") / f"{source}_ubuntu_dists_{distro}"
    release = Path(f"{prefix}_InRelease")
    target = output / f"mirrors.aliyun.com_ubuntu_dists_{distro}"
    subprocess.run(["gpgv", "--keyring", "/usr/share/keyrings/ubuntu-archive-keyring.gpg", str(release)], check=True)
    block = release.read_text().split("\nSHA256:\n", 1)[1].split("\nSHA", 1)[0]
    entries = {parts[2]: parts[0] for line in block.splitlines() if line.startswith(" ") and len(parts := line.split()) == 3}
    for component in ["main", "universe"]:
        name = f"{component}_binary-amd64_Packages"
        packages = Path(f"{prefix}_{name}")
        digest = sha256(packages.read_bytes()).hexdigest()
        assert digest == entries[f"{component}/binary-amd64/Packages"]
        shutil.copyfile(packages, f"{target}_{name}")
    shutil.copyfile(release, f"{target}_InRelease")


root = Path(os.environ["EW_ROOT"]) / "cache" / "P014" / "apt-plan"
indexes = root / "lists"
indexes.mkdir(parents=True, exist_ok=True)
pockets = {"jammy": "archive.ubuntu.com", "jammy-updates": "archive.ubuntu.com", "jammy-security": "mirrors.ustc.edu.cn"}
for distro, source in pockets.items():
    stage_index(source, distro, indexes)
with (root / "ubuntu.list").open("w") as sources:
    for distro in pockets:
        sources.write(f"deb [arch=amd64] https://mirrors.aliyun.com/ubuntu {distro} main universe\n")
