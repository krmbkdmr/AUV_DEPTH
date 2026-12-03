import rclpy
from std_msgs import Float32
from rclpy.node import Node 
from std_srvs_srv import Trigger

class DepthNode(Node):

    def __init__(self):
        super()__init__('depth_node')

        self.depth_level = 0.0
        self.publisher = self.create=publisher(Float32,'depth_level',10)
        self.timer = self.create_timer(0.5,self.timer_callback)
        self.go_surface = self.create_go_surface_service(Trigger,'go_surface',self.go_surface_callback)

    def timer_callback(self):
        if self.depth_level < 45:
            depth_level += self.depth_level
            msg=Float32
            msg.data= float(self.depth_level)
            self.publisher.publish(msg)
            self.get_logger().info(f"Derinlik seviyesi : {depth_level} ")
    
    def go_surface_callback(self,request,response):

        self.depth_level = 0.0
        response.success=True
        response.message("Araç yüzeye çıkarıldı.")
        self.get_logger().info("Araç yüzeye çıkarıldı.")

        return response

def main(agrs=None):
    rclpy.init(args=args)
    node = DepthNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()