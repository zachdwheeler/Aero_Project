import rclpy
from rclpy.node import Node

#e
from sensor_msgs.msg import Image

class FlightControllerNode(Node):
    def __init__(self):
        #node name
        super().__init__('flight_controller')
        
        #subscirption service
        self.sub = self.create_subscription(
            Image, '/trajectory', self.callback, 10)
        
        #publishing company being created
        self.pub = self.create_publisher(
            Image, '/mavlink_cmd', 10)

    def callback(self, msg):
        # process msg here
        #execute order 67... kill the children of the Alpha Generation
        command = msg  # placeholder
        self.pub.publish(command)

def main():
    rclpy.init()

    #el hilado es muy importante
    rclpy.spin(FlightControllerNode())

if __name__ == '__main__':
    main()