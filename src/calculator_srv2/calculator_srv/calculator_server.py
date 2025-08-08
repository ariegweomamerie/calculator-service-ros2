#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from calculator_srv2.srv import Calc
import operator


ops = {
    '+': operator.add,
    '-': operator.sub,
    '*': operator.mul,
    '/': operator.truediv

}

class CalculatorServer(Node):
    def __init__(self):
        super().__init__('calculator_server')
        self.srv = self.create_service(Calc, 'calculate_expression', self.calculate_callback)
        self.get_logger().info('Calculator service is ready.')

    def calculate_callback(self, request, response):
        a = request.a
        b = request.b
        op = request.op.strip()
        try:
            if op not in ops:
                raise ValueError(f"Unsupported operator: '{op}'")
            if op == '/' and b == 0:
                raise ZeroDivisionError("Division by zero is not allowed.")
            response.result = ops[op](a, b)
            self.get_logger().info(f"Computed: {a} {ops} {b} = {response.result}")
            response.error = ''
        except Exception as e:
            response.result = 0.0
            response.error = str(e)
            self.get_logger().error(f"Calculation error: {a}")

        return response

def main(args=None):
    rclpy.init(args=args)
    node = CalculatorServer()
    try: 
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().info("Calculator server stopped manually.")
    finally: 
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()