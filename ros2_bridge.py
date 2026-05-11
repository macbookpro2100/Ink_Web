import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy
from std_msgs.msg import String, Bool
from geometry_msgs.msg import Twist, PoseStamped
from sensor_msgs.msg import BatteryState, Imu
import queue
import threading
import json
import time
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 全局队列 - 与 Flask 共享
flask_to_ros_queue = queue.Queue()
ros_to_flask_queue = queue.Queue()


class Ros2Bridge(Node):
    """ROS2 与 Flask-SocketIO 桥接节点"""
    
    def __init__(self):
        super().__init__('ros2_bridge')
        
        # ============== 订阅者 ==============
        
        # 订阅机器人位置
        self.state_subscription = self.create_subscription(
            PoseStamped,
            '/robot/pose',
            self.pose_callback,
            10
        )
        
        # 订阅电池状态
        self.battery_subscription = self.create_subscription(
            BatteryState,
            '/robot/battery',
            self.battery_callback,
            10
        )
        
        # 订阅 IMU 数据
        self.imu_subscription = self.create_subscription(
            Imu,
            '/robot/imu',
            self.imu_callback,
            10
        )
        
        # ============== 发布者 ==============
        
        # 发布速度控制命令
        self.cmd_vel_publisher = self.create_publisher(
            Twist,
            '/cmd_vel',
            10
        )
        
        # 发布控制命令
        self.control_publisher = self.create_publisher(
            String,
            '/robot/control',
            10
        )
        
        # ============== 状态 ==============
        self.current_pose = {"x": 0.0, "y": 0.0, "z": 0.0}
        self.current_battery = 0.0
        self.robot_connected = False
        
        # 日志
        self.get_logger().info('ROS2 Bridge Node Started')
        
    def pose_callback(self, msg):
        """处理位置信息"""
        self.current_pose = {
            "x": msg.pose.position.x,
            "y": msg.pose.position.y,
            "z": msg.pose.position.z
        }
        self._publish_state()
        
    def battery_callback(self, msg):
        """处理电池信息"""
        self.current_battery = msg.percentage * 100
        self._publish_state()
        
    def imu_callback(self, msg):
        """处理 IMU 数据"""
        data = {
            "orientation": {
                "x": msg.orientation.x,
                "y": msg.orientation.y,
                "z": msg.orientation.z,
                "w": msg.orientation.w
            },
            "angular_velocity": {
                "x": msg.angular_velocity.x,
                "y": msg.angular_velocity.y,
                "z": msg.angular_velocity.z
            }
        }
        ros_to_flask_queue.put({
            'type': 'sensor_data',
            'data': {'imu': data}
        })
        
    def _publish_state(self):
        """发布机器人状态到 Flask"""
        state = {
            "connected": True,
            "battery": self.current_battery,
            "position": self.current_pose,
            "status": "online",
            "timestamp": time.time()
        }
        ros_to_flask_queue.put({
            'type': 'state_update',
            'data': state
        })
        
    def control_callback(self, command_data):
        """处理来自 Flask 的控制命令"""
        try:
            cmd_type = command_data.get('command')
            params = command_data.get('params', {})
            
            if cmd_type == 'move':
                # 发布速度命令
                twist = Twist()
                twist.linear.x = params.get('linear_x', 0.0)
                twist.linear.y = params.get('linear_y', 0.0)
                twist.angular.z = params.get('angular_z', 0.0)
                self.cmd_vel_publisher.publish(twist)
                self.get_logger().info(f"Published velocity: {twist}")
                
            elif cmd_type == 'stop':
                twist = Twist()
                self.cmd_vel_publisher.publish(twist)
                self.get_logger().info("Robot stopped")
                
            elif cmd_type == 'custom':
                # 自定义命令
                msg = String()
                msg.data = json.dumps(params)
                self.control_publisher.publish(msg)
                
        except Exception as e:
            self.get_logger().error(f"Control error: {e}")


def flask_command_processor(bridge_node):
    """处理 Flask 传来的命令"""
    while rclpy.ok():
        try:
            msg = flask_to_ros_queue.get(timeout=1)
            if msg['type'] == 'control':
                bridge_node.control_callback(msg['data'])
        except queue.Empty:
            continue
        except Exception as e:
            bridge_node.get_logger().error(f"Command processing error: {e}")


def main():
    """主函数"""
    rclpy.init()
    
    # 创建桥接节点
    bridge = Ros2Bridge()
    
    # 启动 Flask 命令处理线程
    command_thread = threading.Thread(
        target=flask_command_processor, 
        args=(bridge,), 
        daemon=True
    )
    command_thread.start()
    
    # 运行 ROS2 节点
    try:
        rclpy.spin(bridge)
    except KeyboardInterrupt:
        pass
    finally:
        bridge.get_logger().info('Shutting down ROS2 bridge...')
        bridge.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
