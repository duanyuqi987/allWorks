import asyncio
import hashlib
import json
import os
import shlex
import struct
import subprocess
import sys
from importlib.metadata import version
from pathlib import Path

from cua_sandbox import Sandbox


# 通过 CUA 的虚拟桌面服务执行两个固定命令，核对成功和非零退出值。
async def verify_shell(sandbox):
    kernel = await sandbox.shell.run("uname -a")
    tryout = await sandbox.shell.run("printf W43-P079; exit 7")
    assert kernel.returncode == 0 and kernel.stdout.startswith("Linux "), kernel
    assert (tryout.returncode, tryout.stdout) == (7, "W43-P079"), tryout
    return {"uname": kernel.stdout.strip(), "control_status": tryout.returncode, "control_stdout": tryout.stdout}


# 保存服务返回的未转换 PNG，直接检查 IHDR 尺寸与摘要。
def save_png(image, path):
    assert image[:8] == b"\x89PNG\r\n\x1a\n" and image[12:16] == b"IHDR"
    width, height = struct.unpack(">II", image[16:24])
    assert (width, height) == (640, 480), (width, height)
    path.write_bytes(image)
    return {"width": width, "height": height, "size": len(image), "sha256": hashlib.sha256(image).hexdigest()}


# 使用核心版服务的 Shell 和 Files RPC 抓取并取回同一张 X11 桌面，验证独立传输路径。
async def capture_by_shell(sandbox, path):
    remote = str(path.with_suffix(".remote.png"))
    code = "import sys; from PIL import ImageGrab; ImageGrab.grab(xdisplay=':99').save(sys.argv[1])"
    result = await sandbox.shell.run(shlex.join([sys.executable, "-c", code, remote]))
    assert result.returncode == 0, result.stderr
    return await sandbox.files.read_bytes(remote)


# 连接独立命名空间里的本地服务，改变课程桌面背景后验证第二次来自活桌面。
async def main(phase):
    run = Path(os.environ["EW_RUN_DIR"])
    first_path, second_path = run / "desktop.png", run / "desktop-control.png"
    token = (run / "local-token").read_text().strip()
    async with Sandbox.connect(url="http://127.0.0.1:3211", token=token, telemetry_enabled=False) as sandbox:
        result = await verify_shell(sandbox)
        first = await sandbox.screen.screenshot() if phase == "official" else await capture_by_shell(sandbox, first_path)
        subprocess.run(["xsetroot", "-solid", "#275270"], check=True)
        second = await sandbox.screen.screenshot() if phase == "official" else await capture_by_shell(sandbox, second_path)
    first, second = save_png(first, first_path), save_png(second, second_path)
    assert first["sha256"] != second["sha256"], (first, second)
    result.update(screenshot=first, changed_screenshot=second, native_sdk=version("cua"), mode="direct loopback")
    (run / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result))


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1]))
