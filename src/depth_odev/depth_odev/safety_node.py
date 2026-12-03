import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
from std_msgs.msg import String
from std_srvs.srv import Trigger

class SafetyNode(Node):
    def __init__(self):
        super().__init__("safety_node")
        self.declare_parameter('warn_depth',30.0)
        self.declare_parameter('critical_depth',45.0)
        self.gosurface_client=self.create_client(Trigger,'/go_surface')
        self.go_surface_pending = False

        self.subscription = self.create_subscription(
            Float32,
            '/depth_level',
            self.listener_callback,
            10
        )
        self.publisher=self.create_publisher(
            String,
            '/depth_status',
            10
        )
    def go_surface_response_callback(self,future):
        response = future.result()
        self.get_logger().info(f"Servis cevabı: {response.message}")
        self.go_surface_pending=False

    def listener_callback(self,msg):
        data=msg.data
        status_msg= String()
        warn_parameter = self.get_parameter('warn_depth').get_parameter_value().double_value
        critical_parameter = self.get_parameter('critical_depth').get_parameter_value().double_value
        if data >=  critical_parameter:
            self.get_logger().error(f"Kritik derinlik! = {data}")
            status_msg.data = 'UYARI' 
            if not self.go_surface_pending:             
                self.go_surface_pending = True
                request = Trigger.Request()
                future = self.gosurface_client.call_async(request)
                future.add_done_callback(self.go_surface_response_callback)

        elif data > warn_parameter and data < critical_parameter:
            self.get_logger().warn(f"Çok Derindesiniz.Tehlikeli! = {data}")
            status_msg.data=f'UYARI! SIKINTILI DERİNLİK({data})'
        else:
            self.get_logger().info(f"Güvenli derinliktesiniz. = {data}")
            status_msg.data=f'NORMAL DERİNLİK({data})'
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