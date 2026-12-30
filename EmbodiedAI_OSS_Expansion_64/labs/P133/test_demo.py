import unittest

from demo import FRAME, validate_sample, validate_tool


class SensorReadTest(unittest.TestCase):
    def setUp(self):
        self.sample = {"header": {"frame_id": FRAME}, "temperature": 21.75, "variance": 0.04}

    def test_allowlisted_read(self):
        validate_tool("read_sensor_temperature", {})

    def test_reject_write_tool(self):
        with self.assertRaises(ValueError):
            validate_tool("ros2_topic_pub", {})

    def test_reject_scope_override(self):
        with self.assertRaises(ValueError):
            validate_tool("read_sensor_temperature", {"topic": "/other"})

    def test_accept_known_frame(self):
        self.assertEqual(validate_sample(self.sample)["temperature_c"], 21.75)

    def test_reject_wrong_frame(self):
        with self.assertRaises(ValueError):
            validate_sample({**self.sample, "header": {"frame_id": "other"}})

    def test_reject_nonfinite_measurement(self):
        with self.assertRaises(ValueError):
            validate_sample({**self.sample, "temperature": float("nan")})

    def test_reject_invalid_variance(self):
        with self.assertRaises(ValueError):
            validate_sample({**self.sample, "variance": -1.0})


if __name__ == "__main__":
    unittest.main()
