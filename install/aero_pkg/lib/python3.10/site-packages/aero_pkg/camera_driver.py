import rclpy
from rclpy.node import Node

#e
from sensor_msgs.msg import Image

class CameraDriverNode(Node):
    def __init__(self):
        #node name
        super().__init__('camera_driver')
        
        #publishing company being created
        self.pub = self.create_publisher(
            Image, '/raw_image', 10)
        
        # grab a frame every 33ms accoring to math (if its 30fps maybe i shoulda done 60 idk)
        self.timer = self.create_timer(0.016, self.timer_callback)

    def timer_callback(self):
        # get the raw image here? idk if therese anyothing i need too do
        raw = Image()

        #get the camera capture here zaraius lmk if u want me to do it
        self.pub.publish(raw)

def main():
    rclpy.init()

    #spinning is very important
    rclpy.spin(CameraDriverNode())

if __name__ == '__main__':
    main()