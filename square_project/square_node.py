import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
class SquareTurtle(Node):
    def __init__(self):
        super().__init__('square_turtle')
        self.publisher=self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.timer=self.create_timer(1.0,self.move_turtle)
        self.side_count=0
        self.step_count=0
    def move_turtle(self):
        msg = Twist()
        if True:
            if self.step_count<2:
                msg.linear.x = 1.0
                self.step_count+=1
            else:
                msg.angular.z = 1.57
                self.step_count=0
                self.side_count+=1
            self.publisher.publish(msg)
        else:
            return
def main(args=None):
    rclpy.init(args=args)
    node = SquareTurtle()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
if __name__ == '__main__':
    main()
