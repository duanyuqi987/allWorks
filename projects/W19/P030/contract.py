"""对原始 ExampleApp 的确定性结果与缺失模型早退作回归验证。"""

import math
import os
import re
import resource
import subprocess
import sys
import unittest


BINARY, PRESET, MODEL = sys.argv[1:]


class ExampleContract(unittest.TestCase):
    """验证已发布模型的 CPU 命令输出。"""

    def test_repeated_official_example(self):
        """重复运行获得 29 个关节，并检查第一个关节的位置与增益。"""
        command = [BINARY, PRESET, MODEL]
        outputs = [subprocess.check_output(command, text=True, timeout=15) for _ in range(2)]
        pattern = r"29 joints, q\[0\]=([+\-0-9.]+) kp\[0\]=([0-9.]+) kd\[0\]=([0-9.]+)"
        results = [re.search(pattern, output) for output in outputs]
        self.assertTrue(all(results), outputs)
        self.assertEqual(results[0].groups(), results[1].groups())
        position, kp, kd = map(float, results[0].groups())
        self.assertTrue(math.isfinite(position) and kp > 0 and kd > 0)
        print(results[0].group(0))

    def test_missing_model_rejected(self):
        """模型文件不存在时原始二进制返回失败，无关节输出。"""
        missing = os.path.join(os.environ["EW_RUN_DIR"], "missing-model.onnx")
        result = subprocess.run([BINARY, PRESET, missing], capture_output=True, text=True, timeout=10)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing-model.onnx", result.stderr)
        self.assertNotIn("29 joints", result.stdout)


if __name__ == "__main__":
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    unittest.main(argv=[sys.argv[0]], verbosity=2)
