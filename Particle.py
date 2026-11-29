from typing import ClassVar, Final
import numpy as np
from Vector import Vector4float128, Momentum4float128


class Particle:
    __existing_uids__: ClassVar[dict[str, set[int]]] = {"Particle": set()}
    __particle_dict__: ClassVar[dict[int, "Particle"]] = {}

    def __init_subclass__(cls):
        Particle.__existing_uids__[cls.__name__] = set()

    def __new__(cls, *args, **kwargs):
        new_instance = super().__new__(cls)
        new_uid: int = id(new_instance)
        cls.__existing_uids__[cls.__name__].add(new_uid)
        cls.__particle_dict__[new_uid] = new_instance
        new_instance._uid = new_uid
        return new_instance

    def __init__(self, position: Vector4float128 = Vector4float128(), momentum: Momentum4float128 = Momentum4float128(), mass: np.float128 = np.float128(0.0), charge: np.float128 = np.float128(0.0)) -> None:
        self._uid: int
        momentum.m = mass
        self._position: Vector4float128 = position
        self._momentum: Momentum4float128 = momentum
        self._mass: Final[np.float128] = mass
        self._charge: Final[np.float128] = charge

    def __del__(self) -> None:
        self.__remove_uid__(self.uid)

    @property
    def uid(self) -> int:
        return self._uid

    @classmethod
    def __new_uid__(cls, instance) -> int:
        new_uid: int = id(instance)
        Particle.__existing_uids__[cls.__name__].add(new_uid)
        return new_uid

    @classmethod
    def __remove_uid__(cls, uid: int):
        Particle.__existing_uids__[cls.__name__].remove(uid)

    @classmethod
    def get_all_uids(cls) -> dict[str, set[int]]:
        return Particle.__existing_uids__

    @classmethod
    def get_class_uids(cls) -> set[int]:
        return Particle.__existing_uids__[cls.__name__]

    @classmethod
    def get_particle(cls, uid: int) -> "Particle":
        return Particle.__particle_dict__[uid]

    @property
    def position(self) -> Vector4float128:
        return self._position

    @position.setter
    def position(self, position: Vector4float128) -> None:
        self._position = position

    @property
    def momentum(self) -> Momentum4float128:
        return self._momentum

    @momentum.setter
    def momentum(self, momentum: Momentum4float128) -> None:
        self._momentum = momentum

    @property
    def mass(self) -> np.float128:
        return self._mass

    @property
    def charge(self) -> np.float128:
        return self._charge

    def __repr__(self) -> str:
        return f"Particle(id={self._uid}, position={self.position}, momentum={self.momentum}, mass={self.mass}, charge={self.charge})"


class Electron(Particle):
    __electric_charge__: ClassVar[np.float128] = -np.float128(1.0)
    __mass__: ClassVar[np.float128] = np.float128(0.51099895069)

    def __init__(self, position: Vector4float128 = Vector4float128(), momentum: Momentum4float128 = Momentum4float128()) -> None:
        super().__init__(position, momentum, self.__mass__, self.__electric_charge__)

    def __repr__(self) -> str:
        return f"Electron(id={self._uid}, position={self.position}, momentum={self.momentum})"


class Proton(Particle):
    __electric_charge__: ClassVar[np.float128] = np.float128(1.0)
    __mass__: ClassVar[np.float128] = np.float128(938.27208943)

    def __init__(self, position: Vector4float128 = Vector4float128(), momentum: Momentum4float128 = Momentum4float128()) -> None:
        super().__init__(position, momentum, self.__mass__, self.__electric_charge__)

    def __repr__(self) -> str:
        return f"Proton(id={self._uid}, position={self.position}, momentum={self.momentum})"


class Neutron(Particle):
    __electric_charge__: ClassVar[np.float128] = np.float128(0.0)
    __mass__: ClassVar[np.float128] = np.float128(939.5654219)

    def __init__(self, position: Vector4float128 = Vector4float128(), momentum: Momentum4float128 = Momentum4float128()) -> None:
        super().__init__(position, momentum, self.__mass__, self.__electric_charge__)

    def __repr__(self) -> str:
        return f"Neutron(id={self._uid}, position={self.position}, momentum={self.momentum})"


class Ion(Particle):
    __proton_mass__: ClassVar[np.float128] = np.float128(938.27208943)
    __proton_charge__: ClassVar[np.float128] = np.float128(1.0)
    __neutron_mass__: ClassVar[np.float128] = np.float128(939.5654219)
    __neutron_charge__: ClassVar[np.float128] = np.float128(0.0)

    def __init__(self, N: np.uint, Z: np.uint, position: Vector4float128 = Vector4float128(), momentum: Momentum4float128 = Momentum4float128()):
        assert N >= Z, f"N must be greater than or equal to Z, but N={N} and Z={Z}"
        self._N: np.uint = N
        self._Z: np.uint = Z
        self._protons: np.uint = Z
        self._neutrons: np.uint = N - Z
        total_mass = self._protons * self.__proton_mass__ + self._neutrons * self.__neutron_mass__
        total_charge = self._protons * self.__proton_charge__ + self._neutrons * self.__neutron_charge__
        super().__init__(position, momentum, total_mass, total_charge)

    @property
    def N(self) -> np.uint:  # type: ignore[pep8-naming]
        return self._N

    @property
    def Z(self) -> np.uint:  # type: ignore[pep8-naming]
        return self._Z

    @property
    def protons(self) -> np.uint:
        return self._protons

    @property
    def neutrons(self) -> np.uint:
        return self._neutrons

    def __repr__(self) -> str:
        return f"Ion(id={self._uid}, N={self.N}, Z={self.Z}, position={self.position}, momentum={self.momentum})"


if __name__ == "__main__":
    test_electron = Electron()
    print(test_electron)
    new_momentum = Momentum4float128(test_electron.momentum.boost(Momentum4float128(np.float128(0.), np.float128(0.), np.float128(1.), np.float128(0.6), True)))
    print(new_momentum)
