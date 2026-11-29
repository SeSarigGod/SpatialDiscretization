from typing import Literal, ClassVar, Any
import numpy as np

from Vector import Vector3float128

type octal_pos_binary = Literal[-1, 1]
type octal_pos_none = Literal[0]
type octal_pos_ternary = octal_pos_binary | octal_pos_none
type octal_pos_root = tuple[octal_pos_none, octal_pos_none, octal_pos_none]
type octal_pos_child = tuple[octal_pos_binary, octal_pos_binary, octal_pos_binary]
type octal_pos_tuple = octal_pos_root | octal_pos_child
type octal_pos_id = Literal[0, 1, 2, 3, 4, 5, 6, 7, 8]


class OctalNode:
    tuple_to_id: ClassVar[np.ndarray[tuple[int, int, int], np.dtype[np.int8]]] = np.array((((8, -1, -1), (-1, -1, -1), (-1, -1, -1)), ((-1, -1, -1), (-1, 0, 1), (-1, 2, 3)), ((-1, -1, -1), (-1, 4, 5), (-1, 6, 7))), dtype=np.int8)
    id_to_tuple: ClassVar[tuple[octal_pos_child, octal_pos_child, octal_pos_child, octal_pos_child,
                                octal_pos_child, octal_pos_child, octal_pos_child, octal_pos_child,
                                octal_pos_root]] \
                          = ((1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1),
                             (-1, 1, 1), (-1, 1, -1), (-1, -1, 1), (-1, -1, -1),
                             (0, 0, 0))

    def __init__(self, /, relative_position: octal_pos_tuple | octal_pos_id = 8, world_position: Vector3float128 = Vector3float128(), world_range: Vector3float128 = Vector3float128(), data: list[Any] | None = None, parent: OctalNode | None = None, children: list[OctalNode] | None = None) -> None:
        self._depth: int = 0
        self._root: bool = True
        self._leaf: bool = True

        self._rel_pos: octal_pos_id = OctalNode.to_id(relative_position) if isinstance(relative_position, tuple) else relative_position
        self._world_pos: Vector3float128 = world_position
        self._world_range: Vector3float128 = world_range

        self._data: list[Any] = data if data else []
        self._parent: OctalNode | None = None
        self._children: list[OctalNode] = []

        self.parent: OctalNode | None = parent
        self.children: list[OctalNode] = children if children else []

    @classmethod
    def to_id(cls, position: octal_pos_tuple) -> Literal[0, 1, 2, 3, 4, 5, 6, 7, 8]:
        # pyrefly: ignore[bad-return]
        return OctalNode.tuple_to_id[position]

    @property
    def root(self) -> bool:
        return self._root

    @root.setter
    def root(self, new_root: bool) -> None:
        self._root: bool = new_root

    @property
    def leaf(self) -> bool:
        return self._leaf

    @leaf.setter
    def leaf(self, new_leaf: bool) -> None:
        self._leaf: bool = new_leaf

    @property
    def depth(self) -> int:
        return self._depth

    @depth.setter
    def depth(self, new_depth: int) -> None:
        self._depth: int = new_depth

    @property
    def relative_pos_id(self) -> octal_pos_id:
        return self._rel_pos  # type: ignore[bad-return]

    @relative_pos_id.setter
    def relative_pos_id(self, position: octal_pos_id) -> None:
        self._rel_pos: octal_pos_id = position

    @property
    def relative_pos_tuple(self) -> octal_pos_tuple:
        return OctalNode.id_to_tuple[self._rel_pos]

    @relative_pos_tuple.setter
    def relative_pos_tuple(self, position: octal_pos_tuple) -> None:
        # pyrefly: ignore[bad-assignment]
        self._rel_pos: octal_pos_id = OctalNode.tuple_to_id[position]

    @property
    def world_position(self) -> Vector3float128:
        return self._world_pos

    @world_position.setter
    def world_position(self, new_position: Vector3float128) -> None:
        if self.world_position.isclose(new_position):
            return

        self._world_pos: Vector3float128 = new_position

        if self.children:
            for child in self.children:
                child.world_position = OctalNode.__child_world_position__(parent_node=self, child_node=child)

    @property
    def world_range(self) -> Vector3float128:
        return self._world_range

    @world_range.setter
    def world_range(self, new_range: Vector3float128) -> None:
        if self.world_range.isclose(new_range):
            return

        self._world_range: Vector3float128 = new_range

        if self.children:
            for child in self.children:
                child.world_range = Vector3float128(new_range / 2)
                child.world_position = OctalNode.__child_world_position__(parent_node=self, child_node=child)


    @property
    def data(self) -> list[Any]:
        return self._data

    @data.setter
    def data(self, data: list[Any]) -> None:
        self._data: list[Any] = data

    @property
    def parent(self) -> OctalNode | None:
        return self._parent

    @parent.setter
    def parent(self, new_parent: OctalNode | None) -> None:
        if new_parent:
            self.depth = new_parent.depth + 1
            self.root = False
            self.world_range = Vector3float128(new_parent.world_range / 2)
            self.world_position = OctalNode.__child_world_position__(parent_node=new_parent, child_node=self)
            self._parent = new_parent
        else:
            self.depth = 0
            self.root = True
            self._parent = None

    @property
    def children(self) -> list[OctalNode]:
        return self._children

    @children.setter
    def children(self, new_children: list[OctalNode] | None) -> None:
        if new_children:
            for child in new_children:
                if child not in self.children:
                    child.parent = self

            if self.children:
                for child in self.children:
                    if child not in new_children:
                        child.parent = None

            self.leaf = False
            self._children = new_children
        else:
            if self.children:
                for child in self.children:
                    child.parent = None

            self.leaf = True
            self._children = []

    @staticmethod
    def __child_world_position__(parent_node, child_node) -> Vector3float128:
        world_position_x = parent_node.world_position.x + child_node.world_range.x * child_node.relative_pos_tuple[0]
        world_position_y = parent_node.world_position.y + child_node.world_range.y * child_node.relative_pos_tuple[1]
        world_position_z = parent_node.world_position.z + child_node.world_range.z * child_node.relative_pos_tuple[2]
        return Vector3float128(world_position_x, world_position_y, world_position_z)

    def split(self) -> list[OctalNode]:
        new_children: list[OctalNode] = []

        for i in (0, 1, 2, 3, 4, 5, 6, 7):
            new_children.append(OctalNode(relative_position=i))
        self.children = new_children
        return new_children

    def __repr__(self) -> str:
        cats = []
        if self.root: cats.append("root")
        if self.leaf: cats.append("leaf")
        return f"OctalNode{f'[{', '.join(cats)}]' if cats else ''}({f"depth={self.depth}, relative_position={self.relative_pos_tuple}, " if not self.root else ''}world_position={self.world_position}, world_range={self.world_range})"


def __str__(self) -> str:
        return self.__repr__()


if __name__ == "__main__":
    test_parent = OctalNode()
    test_child = OctalNode()
    print(f"Child Depth: {test_child.depth}")
    test_child.parent = test_parent
    print(f"Child Depth: {test_child.depth}")
    test_child.parent = None
    print(f"Child Depth: {test_child.depth}")
    test_parent.children = [test_child]
    print(f"Child Depth: {test_child.depth}")
    test_parent.children = []
    print(f"Child Depth: {test_child.depth}")
