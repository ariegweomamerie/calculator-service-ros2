#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from calculator_srv2.srv import Calc

class CalculatorClient(Node):
    def __init__(self):
        super().__init__('calculator_client')
        self.cli = self.create_client(Calc, 'calculate_expression')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for service to start...')

    def send_request(self, a, b, op):
        req = Calc.Request()
        req.a = a
        req.b = b
        req.op = op
        future = self.cli.call_async(req)
        rclpy.spin_until_future_complete(self, future)
        return future.result()

def main(args=None):
    rclpy.init(args=args)
    client = CalculatorClient()

    while True:
        try:
            user_input = input("Enter operation (e.g., 5 + 3) or 'q' to quit: ")
            if user_input.lower() == 'q':
                break
            parts = user_input.strip().split()
            if len(parts) != 3:
                print("Invalid input format. Use: number operator number (e.g., 5 + 3)")
                continue

            a = float(parts[0])
            op = parts[1]
            b = float(parts[2])

            response = client.send_request(a, b, op)

            if response.error:
                print(f"Error: {response.error}")
            else:
                print(f"Result: {response.result}")
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"Invalid input: {e}")

    rclpy.shutdown()


if __name__ == '__main__':
    main()
