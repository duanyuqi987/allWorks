"""限定合成诊断的查询范围，校验从桥接收到的 ROS 图。"""

import json


TOPIC = "/p132/diagnostics"
MSG_TYPE = "diagnostic_msgs/msg/DiagnosticArray"
NODES = frozenset({"/p132_diagnostics", "/rosapi", "/rosbridge_websocket"})
TOOLS = frozenset({
    "get_nodes", "get_node_details", "get_topics", "get_topic_type", "get_topic_details", "subscribe_once",
})
GRAPH_SERVICES = frozenset({"/rosapi/get_ros_version", "/rosapi/nodes", "/rosapi/topics"})
TOPIC_SERVICES = frozenset({"/rosapi/topic_type", "/rosapi/publishers", "/rosapi/subscribers"})


def validate_operation(request):
    """仅允许指定的 rosapi 查询和合成话题订阅。"""
    op = request.get("op")
    if op in ("subscribe", "unsubscribe") and request.get("topic") == TOPIC:
        return
    if op == "call_service":
        service, args = request.get("service"), request.get("args", {})
        if isinstance(service, str) and isinstance(args, dict):
            if service in GRAPH_SERVICES and not args:
                return
            if service in TOPIC_SERVICES and args == {"topic": TOPIC}:
                return
            if service == "/rosapi/node_details" and isinstance(args.get("node"), str) and args["node"] in NODES:
                return
    raise ValueError("当前课程只允许合成诊断查询")


def validate_graph(nodes, topics):
    """检查节点、话题、接口类型和数量字段的一致性。"""
    node_names = nodes.get("nodes")
    topic_names = topics.get("topics")
    message_types = topics.get("types")
    if not all(isinstance(items, list) for items in (node_names, topic_names, message_types)):
        raise ValueError("ROS 图字段缺失")
    if nodes.get("node_count") != len(node_names) or topics.get("topic_count") != len(topic_names):
        raise ValueError("ROS 图数量字段不一致")
    if any(not isinstance(name, str) or not name.startswith("/") for name in node_names + topic_names):
        raise ValueError("节点或话题需要完整 ROS 名称")
    if len(topic_names) != len(message_types) or len(set(topic_names)) != len(topic_names):
        raise ValueError("话题和消息类型无法逐项对应")
    mapping = dict(zip(topic_names, message_types))
    if not NODES.issubset(node_names) or mapping.get(TOPIC) != MSG_TYPE:
        raise ValueError("缺少预期的合成诊断节点或消息类型")
    return mapping


if __name__ == "__main__":
    nodes = {"nodes": sorted(NODES), "node_count": len(NODES)}
    topics = {"topics": [TOPIC], "types": [MSG_TYPE], "topic_count": 1}
    print(json.dumps(validate_graph(nodes, topics)))
