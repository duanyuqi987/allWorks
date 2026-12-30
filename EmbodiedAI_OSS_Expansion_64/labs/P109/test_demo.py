from dataclasses import replace
import unittest

from demo import SceneKey, compare_scene


class KitchenSceneTest(unittest.TestCase):
    key = SceneKey(0, 0, 109, "open the top drawer")

    def test_match_same_scene(self):
        compare_scene(self.key, replace(self.key))

    def test_reject_random_layout_sentinel(self):
        with self.assertRaisesRegex(ValueError, "非负整数"):
            SceneKey(-1, 0, 109, "open the top drawer")

    def test_reject_empty_instruction(self):
        with self.assertRaisesRegex(ValueError, "语言指令"):
            SceneKey(0, 0, 109, " ")

    def test_reject_different_seed(self):
        with self.assertRaisesRegex(ValueError, "不一致"):
            compare_scene(self.key, replace(self.key, seed=110))

    def test_reject_different_instruction(self):
        with self.assertRaisesRegex(ValueError, "不一致"):
            compare_scene(self.key, replace(self.key, instruction="close the top drawer"))


if __name__ == "__main__":
    unittest.main()
