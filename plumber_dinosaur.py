#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Rihito Sakai
# SPDX-License-Identifier: BSD-3-Clause

import sys
import select
import termios
import tty

import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32


class PlumberDinosaur(Node):

    def __init__(self):
        super().__init__('plumber_dinosaur')

        self.subscription = self.create_subscription(
            Int32,
            '/map_data',
            self.cactus_callback,
            10
        )

        self.width = 40
        self.player_x = 6
        self.ground_y = 5

        self.obstacles = []
        self.jump_steps = [0, 1, 2, 3, 3, 2, 1, 0]
        self.jump_index = 0

        self.game_over = False
        self.running = True

        self.timer = self.create_timer(0.12, self.update_game)

        self.get_logger().info('Plumber Dinosaur started.')

    def cactus_callback(self, msg):
        if self.game_over:
            return

        self.obstacles.append({
            'x': self.width - 1,
            'height': 1 if msg.data == 0 else 2
        })

    def update_game(self):
        if self.game_over:
            return

        for obstacle in self.obstacles:
            obstacle['x'] -= 1

        self.obstacles = [
            obstacle for obstacle in self.obstacles
            if obstacle['x'] >= 0
        ]

        if self.jump_index < len(self.jump_steps):
            self.jump_index += 1

        player_y = self.ground_y - self.current_jump_height()

        for obstacle in self.obstacles:
            if obstacle['x'] == self.player_x:
                cactus_top = self.ground_y - obstacle['height'] + 1

                if player_y >= cactus_top:
                    self.game_over = True
                    self.get_logger().info('Game Over!')

        self.draw()

    def current_jump_height(self):
        if self.jump_index == 0:
            return 0

        return self.jump_steps[self.jump_index - 1]

    def jump(self):
        if self.jump_index == 0 and not self.game_over:
            self.jump_index = 1

    def restart(self):
        self.obstacles.clear()
        self.jump_index = 0
        self.game_over = False
        self.draw()

    def draw(self):
        screen = [[' ' for _ in range(self.width)] for _ in range(7)]

        for obstacle in self.obstacles:
            x = obstacle['x']

            if 0 <= x < self.width:
                for height in range(obstacle['height']):
                    y = self.ground_y - height
                    screen[y][x] = '#'

        player_y = self.ground_y - self.current_jump_height()
        screen[player_y][self.player_x] = 'D'

        for x in range(self.width):
            screen[6][x] = '_'

        output = '\033[H\033[J'

        for row in screen:
            output += ''.join(row) + '\n'

        if self.game_over:
            output += '\nGAME OVER\n'
            output += 'R: Restart   Q: Quit\n'
        else:
            output += '\nSPACE: Jump   Q: Quit\n'

        sys.stdout.write(output)
        sys.stdout.flush()

    def read_key(self):
        if select.select([sys.stdin], [], [], 0)[0]:
            return sys.stdin.read(1)

        return None


def main(args=None):
    rclpy.init(args=args)

    node = PlumberDinosaur()

    old_settings = termios.tcgetattr(sys.stdin)

    try:
        tty.setcbreak(sys.stdin.fileno())
        node.draw()

        while rclpy.ok() and node.running:
            key = node.read_key()

            if key == ' ':
                node.jump()

            elif key in ('r', 'R') and node.game_over:
                node.restart()

            elif key in ('q', 'Q'):
                node.running = False
                break

            rclpy.spin_once(node, timeout_sec=0.02)

    except KeyboardInterrupt:
        pass

    finally:
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)
        print()
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
