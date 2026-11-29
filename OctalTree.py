from typing import Any

import numpy as np

from OctalNode import OctalNode
from Vector import Vector3float128
from Particle import Particle  # type: ignore[unused-imports]


class OctalTree:
    def __init__(self, node_size: int = 6, max_depth: int = 0) -> None:
        if node_size < 1:
            raise ValueError("Node size must be greater than 0")

        if max_depth < 0:
            raise ValueError("Max depth must be greater than (finite depth) or equal to 0 (infinite depth)")

        self._root: OctalNode = OctalNode()
        self._nodes: list[OctalNode] = [self.root]
        self._points: list[Vector3float128] = []
        self._data: list[Any] = []
        self._depth: int = 0
        self._n: int = node_size
        self._max_depth: int = max_depth
        self._min_point: Vector3float128 = Vector3float128()
        self._max_point: Vector3float128 = Vector3float128()
        self._world_width: Vector3float128 = Vector3float128()
        self._world_range: Vector3float128 = Vector3float128()
        self._world_center: Vector3float128 = Vector3float128()

    @property
    def root(self) -> OctalNode:
        return self._root

    @property
    def nodes(self) -> list[OctalNode]:
        return self._nodes

    @property
    def points(self) -> list[Vector3float128]:
        return self._points

    @property
    def data(self) -> list[Any]:
        return self._data

    @property
    def n(self) -> int:
        return self._n

    @property
    def depth(self) -> int:
        return self._depth

    @property
    def max_depth(self) -> int:
        return self._max_depth

    @property
    def world_width(self) -> Vector3float128:
        return self._world_width

    @world_width.setter
    def world_width(self, value: tuple[Vector3float128, Vector3float128] | Vector3float128) -> None:
        if isinstance(value, Vector3float128):
            self._world_width = value
            self._world_range = Vector3float128(value / 2)
            self._world_center = Vector3float128(self.world_range + self.min_point)
        elif isinstance(value, tuple):
            self._world_width = Vector3float128(value[1] - value[0])
            self._world_range = Vector3float128((value[1] - value[0]) / 2)
            self._world_center = Vector3float128((value[1] + value[0]) / 2)
        else:
            raise TypeError("Invalid type for setting range")

    @property
    def world_range(self) -> Vector3float128:
        return self._world_range

    @property
    def world_center(self) -> Vector3float128:
        return self._world_center

    @property
    def min_point(self) -> Vector3float128:
        return self._min_point

    @property
    def max_point(self) -> Vector3float128:
        return self._max_point

    def add_points(self, points: list[Vector3float128] | tuple[Vector3float128, ...] | Vector3float128) -> None:
        self.grow(points)
        if isinstance(points, (list, tuple)):
            self.points.extend(points)
        else:
            self.points.append(points)

    def split_node(self, node: OctalNode | int) -> None:
        if isinstance(node, int):
            node = self.nodes[node]
        new_children = node.split()
        self.nodes.extend(new_children)

    def node_range(self, node: OctalNode | int) -> Vector3float128:
        if isinstance(node, int):
            node = self.nodes[node]

        return Vector3float128(self.world_width / (2 ** (node.depth + 1)))

    def node_to_world(self, node: OctalNode | int) -> Vector3float128:
        if isinstance(node, int):
            node = self.nodes[node]

        x_pos, y_pos, z_pos = 0, 0, 0
        proc_node = node
        while proc_node:
            x_pos += proc_node.relative_pos_tuple[0] / (2**proc_node.depth)
            y_pos += proc_node.relative_pos_tuple[1] / (2**proc_node.depth)
            z_pos += proc_node.relative_pos_tuple[2] / (2**proc_node.depth)
            proc_node = proc_node.parent

        x_pos = x_pos * self.world_range.x + (self.max_point.x + self.min_point.x) / 2
        y_pos = y_pos * self.world_range.y + (self.max_point.y + self.min_point.y) / 2
        z_pos = z_pos * self.world_range.z + (self.max_point.z + self.min_point.z) / 2

        return Vector3float128(x_pos, y_pos, z_pos)

    def world_to_node(self, point: Vector3float128) -> OctalNode:
        if point.x < self.min_point.x or point.x > self.max_point.x or \
           point.y < self.min_point.y or point.y > self.max_point.y or \
           point.z < self.min_point.z or point.z > self.max_point.z:
            raise ValueError("Point is outside of the OctalTree's range")

        current_node = self.root

        while current_node.children:
            node_pos = self.node_to_world(current_node)
            node_x = 1 if point.x >= node_pos.x else -1
            node_y = 1 if point.y >= node_pos.y else -1
            node_z = 1 if point.z >= node_pos.z else -1

            current_node = current_node.children[OctalNode.tuple_to_id[(node_x, node_y, node_z)]]

        return current_node

    def build(self) -> bool:
        self._root = OctalNode(world_position=self.world_center, world_range=self.world_range)
        self._nodes = [self.root]
        self._depth = 0

        points_to_assign = list(range(len(self.points)))
        while points_to_assign:
            index = points_to_assign.pop()
            point = self.points[index]
            assigned_node = self.world_to_node(point)
            if len(assigned_node.data) < self.n:
                assigned_node.data.append(index)
            elif len(assigned_node.data) == self.n:
                self.split_node(assigned_node)
                points_to_assign.extend(assigned_node.data)
                points_to_assign.append(index)
                assigned_node.data = []
            else:
                return False

        return True

    def __grow__(self, point: Vector3float128):
        self._min_point = Vector3float128(np.minimum(self.min_point.xyz, point.xyz))
        self._max_point = Vector3float128(np.maximum(self.max_point.xyz, point.xyz))

    def grow(self, points: list[Vector3float128] | tuple[Vector3float128, ...] | Vector3float128) -> None:
        old_min_point = self.min_point.copy()
        old_max_point = self.max_point.copy()

        if isinstance(points, (list, tuple)):
            for point in points:
                self.__grow__(point)
        else:
            self.__grow__(points)

        # pyrefly: ignore[bad-argument-type]
        if not (self.min_point.isclose(old_min_point) and self.max_point.isclose(old_max_point)):
            self.world_width = self.min_point, self.max_point
            self.root.world_range = self.world_range
            self.root.world_position = self.world_center


if __name__ == "__main__":
    test_tree = OctalTree(node_size=1)
    test_tree.add_points([Vector3float128(-2.0, -2.0, -2.0), Vector3float128(1.0, 1.0, 1.0), Vector3float128(8.0, 8.0, 8.0)])
    test_tree.split_node(0)
    test_tree.split_node(1)
    print(test_tree.root)
    print(test_tree.nodes[1])
    print(test_tree.nodes[8])
    print(test_tree.nodes[9])
    test_tree.build()
    print(len(test_tree.nodes))
