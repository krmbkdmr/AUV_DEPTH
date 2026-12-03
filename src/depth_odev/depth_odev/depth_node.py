import rclpy
from std_msgs.msg import Float32
from rclpy.node import Node 
from std_srvs.srv import Trigger

class DepthNode(Node):

    def __init__(self):
        super().__init__('depth_node')

        self.depth_level = 0.0

        self.publisher = self.create_publisher(Float32,'/depth_level',10)
        self.timer = self.create_timer(0.5,self.timer_callback)
        
        self.declare_parameter("dive_rate",1.0)

        self.go_surface = self.create_service(Trigger,'/go_surface',self.go_surface_callback)

    def timer_callback(self):
        my_parameter = self.get_parameter('dive_rate').get_parameter_value().double_value
        if self.depth_level < 50:
            self.depth_level = min(self.depth_level + my_parameter / 2, 50.0)
            msg=Float32()
            msg.data= float(self.depth_level)
            self.publisher.publish(msg)
            self.get_logger().info(f"Derinlik seviyesi : {self.depth_level} ")
    
    def go_surface_callback(self,request,response):

        self.depth_level = 0.0
        response.success=True
        response.message = "Araç yüzeye çıkarıldı."
        self.get_logger().info("Araç yüzeye çıkarıldı.")

        return response

def main(args=None):
    rclpy.init(args=args)
    node = DepthNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()