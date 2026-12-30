import unittest

from demo import MSG_TYPE, NODES, TOPIC, validate_graph, validate_operation


class ReadOnlyPolicyTest(unittest.TestCase):
    def test_allows_read_and_synthetic_subscription(self):
        validate_operation({"op": "call_service", "service": "/rosapi/topics", "args": {}})
        validate_operation({"op": "subscribe", "topic": TOPIC})
        validate_operation({"op": "unsubscribe", "topic": TOPIC})

    def test_rejects_publish_and_parameter_write(self):
        with self.assertRaises(ValueError):
            validate_operation({"op": "publish", "topic": TOPIC})
        with self.assertRaises(ValueError):
            validate_operation({"op": "call_service", "service": "/rosapi/set_param"})

    def test_rejects_unrelated_reads(self):
        with self.assertRaises(ValueError):
            validate_operation({"op": "subscribe", "topic": "/p132/unlisted"})
        with self.assertRaises(ValueError):
            validate_operation({"op": "call_service", "service": "/rosapi/node_details",
                                "args": {"node": "/p132/unlisted"}})


class GraphValidationTest(unittest.TestCase):
    def setUp(self):
        self.nodes = {"nodes": sorted(NODES), "node_count": len(NODES)}
        self.topics = {"topics": [TOPIC], "types": [MSG_TYPE], "topic_count": 1}

    def test_accepts_aligned_graph(self):
        self.assertEqual(validate_graph(self.nodes, self.topics), {TOPIC: MSG_TYPE})

    def test_rejects_inconsistent_counts(self):
        with self.assertRaises(ValueError):
            validate_graph(self.nodes, {**self.topics, "topic_count": 9})

    def test_rejects_missing_or_wrong_type(self):
        with self.assertRaises(ValueError):
            validate_graph(self.nodes, {**self.topics, "types": []})
        with self.assertRaises(ValueError):
            validate_graph(self.nodes, {**self.topics, "types": ["std_msgs/msg/String"]})


if __name__ == "__main__":
    unittest.main()
