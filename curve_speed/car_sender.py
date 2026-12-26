"""テスト用に、速度とカーブの半径を送るノード."""
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import Float32


class CarSender(Node):
    """1 秒ごとに速度を 5 km/h ずつ上げ、80 km/h を超えたら 30 に戻す."""

    def __init__(self):
        super().__init__('car_sender')
        self.radius = 50.0  # カーブの半径 [m]
        self.speed = 30.0  # 今の速度 [km/h]
        self.radius_pub = self.create_publisher(Float32, 'curve_radius', 10)
        self.speed_pub = self.create_publisher(Float32, 'speed_kmh', 10)
        self.create_timer(1.0, self.send)

    def send(self):
        """半径と速度を送り、次の速度を決める."""
        self.radius_pub.publish(Float32(data=self.radius))
        self.speed_pub.publish(Float32(data=self.speed))
        self.speed += 5.0
        if self.speed > 80.0:
            self.speed = 30.0


def main():
    rclpy.init()
    node = CarSender()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
