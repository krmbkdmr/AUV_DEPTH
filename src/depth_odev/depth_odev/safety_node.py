import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
from std_msgs.msg import String

class SafetyNode(Node):
    def __init__(self):
        super().__init__("safety_node")
        self.declare_parameter('warn_depth',30.0)
        self.publisher=self.create_publisher(
            String,
            '/depth_status',
            10
        )
        self.subscription = self.create_subscription(
            Float32,
            '/depth_level',
            self.listener_callback,
            10
        )

    def listener_callback(self,msg):
        data=msg.data
        status_msg= String()
        warn_parameter = self.get_parameter('warn_depth').get_parameter_value().double_value
        if data > warn_parameter:
            self.get_logger().warn(f"Çok Derindesiniz.Tehlikeli! = {data}")
            status_msg.data='UYARI'
        else:
            self.get_logger().info(f"Güvenli derinliktesiniz. = {data}")
            status_msg.data='NORMAL'
        self.publisher.publish(status_msg)


def main(args=None):
    rclpy.init(args=args)
    node = SafetyNode()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()

if __name__== '__main__':
    main()