"""运行官方发行包附带的加载用例和 cartpole/balance 确定性用例。"""

import unittest

from dm_control.suite import loader_test, suite_test


def build_suite():
    """选中本课程所用的参数组合，绕开需要渲染的测试。"""
    loader = unittest.defaultTestLoader
    loading = loader.loadTestsFromModule(loader_test)
    candidates = loader.loadTestsFromTestCase(suite_test.SuiteTest)
    matching = [test for test in candidates if "test_environment_is_deterministic" in test.id()
                and "'cartpole'" in str(test) and "'balance'" in str(test)]
    if len(matching) != 1:
        raise RuntimeError("官方发行包应包含恰好一个 cartpole/balance 确定性用例")
    return unittest.TestSuite([loading, *matching])


if __name__ == "__main__":
    result = unittest.TextTestRunner(verbosity=2).run(build_suite())
    raise SystemExit(0 if result.wasSuccessful() else 1)
