"""在本进程把已探测的 SAPIEN PCI 设备传给 ManiSkill。"""

from contextlib import contextmanager
from unittest.mock import patch

import sapien
from mani_skill.envs.utils.system import backend


@contextmanager
def software_backend():
    """保留完整 PCI 字符串，避免上游把其中的冒号当成后端分隔符。"""
    renderer = sapien.render.RenderSystem()
    device = renderer.device
    assert device.name.startswith("llvmpipe") and device.can_render(), device.name
    address = str(device)
    original = backend.parse_backend_device_id

    def parse_backend(name):
        """仅对已验证的本机软件设备绕过冒号切分。"""
        if name == address:
            return address, None
        return original(name)

    with patch.object(backend, "parse_backend_device_id", parse_backend):
        yield address
