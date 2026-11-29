from typing import *
from utils.type_aliases import *

from vector import VectorNumpy2D, VectorNumpy3D, VectorNumpy4D, MomentumNumpy2D, MomentumNumpy3D, MomentumNumpy4D
import numpy as np


# noinspection DuplicatedCode,overloads
class Vector2[Tx: ScalarType, Ty: ScalarType](VectorNumpy2D):
    """
    A 2-dimensional generic vector class.
    """

    @overload
    def __new__(cls, x: Tx, y: Ty) -> Vector2[Tx, Ty]: ...
    @overload
    def __new__(cls, values: tuple[Tx, Ty]) -> Vector2[Tx, Ty]: ...
    @overload
    def __new__(cls, vector: VectorNumpy2D | np.ndarray[tuple[int, int] | tuple[int], ScalarDType]) -> Vector2[Tx, Ty]: ...

    # noinspection bad-return
    def __new__(cls, x: VectorNumpy2D | np.ndarray[tuple[int, int] | tuple[int], ScalarDType] | tuple[Tx, Ty] | Tx, y: Ty) -> Vector2[Tx, Ty]:
        """
        Creates a new generic :py:class:`Vector2` instance with the given components.
        :param x: x-component.
        :param y: y-component.
        :returns: :py:class:`Vector2[Tx, Ty]`.
        """
        if isinstance(x, VectorNumpy2D):
            _x, _y = x.x, x.y
            _x = _x[0] if _x.ndim else _x[()]
            _y = _y[0] if _y.ndim else _y[()]
            return super().__new__(cls, (_x, _y), dtype=[('x', type(_x)), ('y', type(_y))])
        elif isinstance(x, np.ndarray):
            if isinstance(y, np.ndarray):
                _x, _y = x, y
                _x = _x[0] if _x.ndim else _x[()]
                _y = _y[0] if _y.ndim else _y[()]
                return super().__new__(cls, (_x, _y), dtype=[('x', type(_x)), ('y', type(_y))])
            else:
                _x, _y = x[0], x[1]
                _x = _x[0] if _x.ndim else _x[()]
                _y = _y[0] if _y.ndim else _y[()]
                return super().__new__(cls, (_x, _y), dtype=[('x', type(_x)), ('y', type(_y))])
        elif isinstance(x, tuple):
            return super().__new__(cls, x, dtype=[('x', type(x[0])), ('y', type(x[1]))])
        else:
            return super().__new__(cls, (x, y), dtype=[('x', type(x)), ('y', type(y))])

    @override
    @property
    def x(self) -> Tx:
        """
        Returns the x-component of the vector.
        :return: Tx
        """
        return super().x

    @x.setter
    def x(self, value: Tx) -> None:  # type: ignore[bad-return]
        """
        Sets the x-component of the vector.
        :param value: The new value for the x-component.
        :return: None
        """
        self['x'] = value

    @override
    @property
    def y(self) -> Ty:
        """
        Returns the y-component of the vector.
        :return: Ty
        """
        return super().y

    @y.setter
    def y(self, value: Ty) -> None:  # type: ignore[bad-return]
        """
        Sets the y-component of the vector.
        :param value: The new value for the y-component.
        :return: None
        """
        self['y'] = value

    @property
    def xy(self) -> tuple[Tx, Ty]:
        """
        Returns a tuple containing the x- and y-components of the vector.
        :return: tuple[Tx, Ty]
        """
        return self.x, self.y


# noinspection DuplicatedCode,overloads,bad-assignment
class Vector2int(Vector2[*tuple[int, int]]):
    """
    A 2-dimensional integer vector class.
    Equivalent to :py:class:`Vector2[int, int]`.
    """

    @overload
    def __new__(cls, x: int = 0, y: int = 0) -> Vector2int: ...
    @overload
    def __new__(cls, values: tuple[int, int] = (0, 0)) -> Vector2int: ...
    @overload
    def __new__(cls, vector: VectorNumpy2D | np.ndarray[tuple[int, int] | tuple[int], IntDType] = np.array((0, 0), dtype=integer)) -> Vector2int: ...

    # noinspection bad-return
    def __new__(cls, x: VectorNumpy2D | np.ndarray[tuple[int, int] | tuple[int], IntDType] | tuple[int, int] | int = 0, y: int = 0) -> Vector2int:
        """
        Creates a new :py:class:`Vector2int` instance with the given components.
        :param x: x-component.
        :param y: y-component.
        :returns: :py:class:`Vector2int` === :py:class:`Vector2[int, int]`.
        """
        return super().__new__(cls, x, y)


# noinspection DuplicatedCode,overloads
class Vector2float(Vector2[*tuple[FloatType, FloatType]]):
    """
    A 2-dimensional float vector class.
    Equivalent to :py:class:`Vector2[FloatType, FloatType]`.
    """

    @overload
    def __new__(cls, x: FloatType = 0.0, y: FloatType = 0.0) -> Vector2float: ...
    @overload
    def __new__(cls, values: tuple[FloatType, FloatType] = (0.0, 0.0)) -> Vector2float: ...
    @overload
    def __new__(cls, vector: VectorNumpy2D | np.ndarray[tuple[int, int] | tuple[int], FloatDType] = np.array((0., 0.), dtype=floating)) -> Vector2float: ...

    # noinspection bad-return
    def __new__(cls, x: VectorNumpy2D | np.ndarray[tuple[int, int] | tuple[int], FloatDType] | tuple[FloatType, FloatType] | FloatType = 0.0, y: FloatType = 0.0) -> Vector2float:
        """
        Creates a new :py:class:`Vector2float` instance with the given components.
        :param x: x-component.
        :param y: y-component.
        :returns: :py:class:`Vector2float` === :py:class:`Vector2[FloatType, FloatType]`.
        """
        return super().__new__(cls, x, y)


# noinspection DuplicatedCode,overloads
class Vector3[Tx: ScalarType, Ty: ScalarType, Tz: ScalarType](VectorNumpy3D):
    """
    A 3-dimensional generic vector class.
    """

    @overload
    def __new__(cls, x: Tx, y: Ty, z: Tz) -> Vector3[Tx, Ty, Tz]: ...
    @overload
    def __new__(cls, values: tuple[Tx, Ty, Tz]) -> Vector3[Tx, Ty, Tz]: ...
    @overload
    def __new__(cls, vector: VectorNumpy3D | np.ndarray[tuple[int, int] | tuple[int], ScalarDType]) -> Vector3[Tx, Ty, Tz]: ...

    # noinspection bad-return
    def __new__(cls, x: VectorNumpy3D | np.ndarray[tuple[int, int] | tuple[int], ScalarDType] | tuple[Tx, Ty, Tz] | Tx, y: Ty | None = None, z: Tz | None = None) -> Vector3[Tx, Ty, Tz]:
        """
        Creates a new generic :py:class:`Vector3` instance with the given components.
        :param x: x-component.
        :param y: y-component.
        :param z: z-component.
        :returns: :py:class:`Vector3[Tx, Ty, Tz]`.
        """
        if isinstance(x, VectorNumpy3D):
            _x, _y, _z = x.x, x.y, x.z
            _x = _x[0] if _x.ndim else _x[()]
            _y = _y[0] if _y.ndim else _y[()]
            _z = _z[0] if _z.ndim else _z[()]
            return super().__new__(cls, (_x, _y, _z), dtype=[('x', type(_x)), ('y', type(_y)), ('z', type(_z))])
        elif isinstance(x, np.ndarray):
            if isinstance(y, np.ndarray) and isinstance(z, np.ndarray):
                _x, _y, _z = x, y, z
                _x = _x[0] if _x.ndim else _x[()]
                _y = _y[0] if _y.ndim else _y[()]
                _z = _z[0] if _z.ndim else _z[()]
                return super().__new__(cls, (_x, _y, _z), dtype=[('x', type(_x)), ('y', type(_y)), ('z', type(_z))])
            else:
                _x, _y, _z = x[0], x[1], x[2]
                _x = _x[0] if _x.ndim else _x[()]
                _y = _y[0] if _y.ndim else _y[()]
                _z = _z[0] if _z.ndim else _z[()]
                return super().__new__(cls, (_x, _y, _z), dtype=[('x', type(_x)), ('y', type(_y)), ('z', type(_z))])
        elif isinstance(x, tuple):
            return super().__new__(cls, x, dtype=[('x', type(x[0])), ('y', type(x[1])), ('z', type(x[2]))])
        else:
            return super().__new__(cls, (x, y, z), dtype=[('x', type(x)), ('y', type(y)), ('z', type(z))])

    @override
    @property
    def x(self) -> Tx:
        """
        Returns the x-component of the vector.
        :return: Tx
        """
        x_value = super().x
        if x_value.ndim == 1 and len(x_value) == 1:
            return x_value[0]
        elif x_value.ndim == 0:
            return x_value[()]
        else:
            return x_value

    @x.setter
    def x(self, value: Tx) -> None:  # type: ignore[bad-return]
        """
        Sets the x-component of the vector.
        :param value: The new value for the x-component.
        :return: None
        """
        self['x'] = value

    @override
    @property
    def y(self) -> Ty:
        """
        Returns the y-component of the vector.
        :return: Ty
        """
        y_value = super().y
        if y_value.ndim == 1 and len(y_value) == 1:
            return y_value[0]
        elif y_value.ndim == 0:
            return y_value[()]
        else:
            return y_value

    @y.setter
    def y(self, value: Ty) -> None:  # type: ignore[bad-return]
        """
        Sets the y-component of the vector.
        :param value: The new value for the y-component.
        :return: None
        """
        self['y'] = value

    @override
    @property
    def z(self) -> Tz:
        """
        Returns the z-component of the vector.
        :return: Tz
        """
        z_value = super().z
        if z_value.ndim == 1 and len(z_value) == 1:
            return z_value[0]
        elif z_value.ndim == 0:
            return z_value[()]
        else:
            return z_value

    @z.setter
    def z(self, value: Tz) -> None:  # type: ignore[bad-return]
        """
        Sets the z-component of the vector.
        :param value: The new value for the z-component.
        :return: None
        """
        self['z'] = value

    @property
    def xy(self) -> tuple[Tx, Ty]:
        """
        Returns a tuple containing the x- and y-components of the vector.
        :return: tuple[Tx, Ty]
        """
        return self.x, self.y

    @property
    def xz(self) -> tuple[Tx, Tz]:
        """
        Returns a tuple containing the x- and z-components of the vector.
        :return: tuple[Tx, Tz]
        """
        return self.x, self.z

    @property
    def yz(self) -> tuple[Ty, Tz]:
        """
        Returns a tuple containing the y- and z-components of the vector.
        :return: tuple[Ty, Tz]
        """
        return self.y, self.z

    @property
    def xyz(self) -> tuple[Tx, Ty, Tz]:
        """
        Returns a tuple containing the x-, y-, and z-components of the vector.
        :return: tuple[Tx, Ty, Tz]
        """
        return self.x, self.y, self.z


# noinspection DuplicatedCode,overloads,bad-assignment
class Vector3int(Vector3[*tuple[int, int, int]]):
    """
    A 3-dimensional integer vector class.
    Equivalent to :py:class:`Vector3[int, int, int]`.
    """

    @overload
    def __new__(cls, x: int = 0, y: int = 0, z: int = 0) -> Vector3int: ...
    @overload
    def __new__(cls, values: tuple[int, int, int] = (0, 0, 0)) -> Vector3int: ...
    @overload
    def __new__(cls, vector: VectorNumpy3D | np.ndarray[tuple[int, int] | tuple[int], IntDType] = np.array((0, 0, 0), dtype=integer)) -> Vector3int: ...

    # noinspection bad-return
    def __new__(cls, x: VectorNumpy3D | np.ndarray[tuple[int, int] | tuple[int], IntDType] | tuple[int, int, int] | int = 0, y: int = 0, z: int = 0) -> Vector3int:
        """
        Creates a new :py:class:`Vector3int` instance with the given components.

        Unspecified components default to 0.
        :param x: x-component.
        :param y: y-component.
        :param z: z-component.
        :returns: :py:class:`Vector3int` === :py:class:`Vector3[int, int, int]`.
        """
        return super().__new__(cls, x, y, z)


# noinspection DuplicatedCode,overloads
class Vector3float(Vector3[*tuple[FloatType, FloatType, FloatType]]):
    """
    A 3-dimensional float vector class.
    Equivalent to :py:class:`Vector3[FloatType, FloatType, FloatType]`.
    """

    @overload
    def __new__(cls, x: FloatType = 0.0, y: FloatType = 0.0, z: FloatType = 0.0) -> Vector3float: ...
    @overload
    def __new__(cls, values: tuple[FloatType, FloatType, FloatType] = (0.0, 0.0, 0.0)) -> Vector3float: ...
    @overload
    def __new__(cls, vector: VectorNumpy3D | np.ndarray[tuple[int, int] | tuple[int], FloatDType] = np.array((0., 0., 0.), dtype=floating)) -> Vector3float: ...

    # noinspection bad-return
    def __new__(cls, x: VectorNumpy3D | np.ndarray[tuple[int, int] | tuple[int], FloatDType] | tuple[FloatType, FloatType, FloatType] | FloatType = 0.0, y: FloatType = 0.0, z: FloatType = 0.0) -> Vector3float:
        """
        Creates a new :py:class:`Vector3float` instance with the given components.

        Unspecified components default to 0.0.
        :param x: x-component.
        :param y: y-component.
        :param z: z-component.
        :returns: :py:class:`Vector3float` === :py:class:`Vector3[FloatType, FloatType, FloatType]`.
        """
        return super().__new__(cls, x, y, z)


# noinspection DuplicatedCode,overloads
class Vector3float128(Vector3[*tuple[np.float128, np.float128, np.float128]]):
    """
    A 3-dimensional :py:class:`numpy.float128` vector class.
    Equivalent to :py:class:`Vector3[np.float128, np.float128, np.float128]`.
    """

    @overload
    def __new__(cls, x: FloatType = float128(0.0), y: FloatType = float128(0.0), z: FloatType = float128(0.0)) -> Vector3float128: ...
    @overload
    def __new__(cls, values: tuple[FloatType, FloatType, FloatType] = (float128(0.0), float128(0.0), float128(0.0))) -> Vector3float128: ...
    @overload
    def __new__(cls, vector: VectorNumpy3D | np.ndarray[tuple[int, int] | tuple[int], FloatDType] = np.array((0., 0., 0.), dtype=float128)) -> Vector3float128: ...

    # noinspection bad-return
    def __new__(cls, x: VectorNumpy3D | np.ndarray[tuple[int, int] | tuple[int], FloatDType] | tuple[FloatType, FloatType, FloatType] | FloatType = float128(0.0), y: FloatType = float128(0.0), z: FloatType = float128(0.0)) -> Vector3float128:
        """
        Creates a new :py:class:`Vector3float128` instance with the given components.

        Unspecified components default to 0.0.
        :param x: x-component.
        :param y: y-component.
        :param z: z-component.
        :returns: :py:class:`Vector3float128` === :py:class:`Vector3[float128, float128, float128]`.
        """
        if not isinstance(x, float128):
            x = float128(x)
            if not isinstance(y, float128): y = float128(y)
            if not isinstance(z, float128): z = float128(z)
        if isinstance(x, tuple):
            _x0 = x[0] if isinstance(x[0], float128) else float128(x[0])
            _x1 = x[1] if isinstance(x[1], float128) else float128(x[1])
            _x2 = x[2] if isinstance(x[2], float128) else float128(x[2])
            x = (_x0, _x1, _x2)
        if isinstance(x, np.ndarray):
            if x.dtype.fields:
                new_dtype = []
                for name in x.dtype.fields:  # type: ignore[pycharm:not-iterable]
                    new_dtype.append((name, float128))
                x = x.astype(dtype=new_dtype, copy=False)
            else:
                if not np.isdtype(x.dtype, float128):
                    x = x.astype(dtype=float128, copy=False)
        return super().__new__(cls, x, y, z)


# noinspection DuplicatedCode,overloads,unresolved-references
class Vector4[Tx: ScalarType, Ty: ScalarType, Tz: ScalarType, Tt: ScalarType](VectorNumpy4D):
    """
    A 4-dimensional generic vector class.
    """

    @overload
    def __new__(cls, x: Tx, y: Ty, z: Tz, t: Tt, /, proper: bool = False) -> Vector4[Tx, Ty, Tz, Tt]: ...
    @overload
    def __new__(cls, values: tuple[Tx, Ty, Tz, Tt], /, proper: bool = False) -> Vector4[Tx, Ty, Tz, Tt]: ...
    @overload
    def __new__(cls, vector: VectorNumpy4D | np.ndarray[tuple[int, int] | tuple[int], ScalarDType], /, proper: bool = False) -> Vector4[Tx, Ty, Tz, Tt]: ...

    # noinspection bad-return
    def __new__(cls, x: VectorNumpy4D | np.ndarray[tuple[int, int] | tuple[int], ScalarDType] | tuple[Tx, Ty, Tz, Tt] | Tx, y: Ty, z: Tz, t: Tt, /, proper: bool = False) -> Vector4[Tx, Ty, Tz, Tt]:
        """
        | Creates a new generic :py:class:`Vector4` instance with the given components.
        | --------------------------------------------------------------------------------------------------------------
        | The fourth component type is determined based on the ``proper`` parameter.
        | If ``proper`` is set to ``True``, then the time-component is proper time (*'tau'*).
        | If ``proper`` is set to ``False``, then the time-component is coordinate time (*'t'*).
        :param x: x-component.
        :param y: y-component.
        :param z: z-component.
        :param t: time-component.
        :param proper: True indicates the fourth component is proper time, False indicates it is coordinate time.
        :returns: :py:class:`Vector4[Tx, Ty, Tz, Tt]`.
        """
        if proper:
            fourth_component: Literal['t', 'tau'] = 'tau'
        else:
            fourth_component: Literal['t', 'tau'] = 't'

        if isinstance(x, VectorNumpy4D):
            _x, _y, _z, _t = x.x, x.y, x.z, getattr(x, fourth_component)
            _x = _x[0] if _x.ndim else _x[()]
            _y = _y[0] if _y.ndim else _y[()]
            _z = _z[0] if _z.ndim else _z[()]
            _t = _t[0] if _t.ndim else _t[()]
            new_instance = super().__new__(cls, (_x, _y, _z, _t), dtype=[('x', type(_x)), ('y', type(_y)), ('z', type(_z)), (fourth_component, type(_t))])
        elif isinstance(x, np.ndarray):
            if isinstance(y, np.ndarray) and isinstance(z, np.ndarray) and isinstance(t, np.ndarray):
                _x, _y, _z, _t = x, y, z, t
                _x = _x[0] if _x.ndim else _x[()]
                _y = _y[0] if _y.ndim else _y[()]
                _z = _z[0] if _z.ndim else _z[()]
                _t = _t[0] if _t.ndim else _t[()]
                new_instance = super().__new__(cls, (_x, _y, _z, _t), dtype=[('x', type(_x)), ('y', type(_y)), ('z', type(_z)), (fourth_component, type(_t))])
            else:
                _x, _y, _z, _t = x[0], x[1], x[2], x[3]
                _x = _x[0] if _x.ndim else _x[()]
                _y = _y[0] if _y.ndim else _y[()]
                _z = _z[0] if _z.ndim else _z[()]
                _t = _t[0] if _t.ndim else _t[()]
                new_instance = super().__new__(cls, (_x, _y, _z, _t), dtype=[('x', type(_x)), ('y', type(_y)), ('z', type(_z)), (fourth_component, type(_t))])
        elif isinstance(x, tuple):
            new_instance = super().__new__(cls, x, dtype=[('x', type(x[0])), ('y', type(x[1])), ('z', type(x[2])), (fourth_component, type(x[3]))])
        else:
            new_instance = super().__new__(cls, (x, y, z, t), dtype=[('x', type(x)), ('y', type(y)), ('z', type(z)), (fourth_component, type(t))])

        new_instance._fourth_component = fourth_component
        return new_instance

    @property
    def temporal_component_type(self) -> Literal['t', 'tau']:
        return self._fourth_component  # type: ignore[bad-return]

    @override
    @property
    def x(self) -> Tx:
        """
        Returns the x-component of the vector.
        :return: Tx
        """
        x_value = super().x
        if x_value.ndim == 1 and len(x_value) == 1:
            return x_value[0]
        elif x_value.ndim == 0:
            return x_value[()]
        else:
            return x_value

    @x.setter
    def x(self, value: Tx) -> None:  # type: ignore[bad-return]
        """
        Sets the x-component of the vector.
        :param value: The new value for the x-component.
        :return: None
        """
        self['x'] = value

    @override
    @property
    def y(self) -> Ty:
        """
        Returns the y-component of the vector.
        :return: Ty
        """
        y_value = super().y
        if y_value.ndim == 1 and len(y_value) == 1:
            return y_value[0]
        elif y_value.ndim == 0:
            return y_value[()]
        else:
            return y_value

    @y.setter
    def y(self, value: Ty) -> None:  # type: ignore[bad-return]
        """
        Sets the y-component of the vector.
        :param value: The new value for the y-component.
        :return: None
        """
        self['y'] = value

    @override
    @property
    def z(self) -> Tz:
        """
        Returns the z-component of the vector.
        :return: Tz
        """
        z_value = super().z
        if z_value.ndim == 1 and len(z_value) == 1:
            return z_value[0]
        elif z_value.ndim == 0:
            return z_value[()]
        else:
            return z_value

    @z.setter
    def z(self, value: Tz) -> None:  # type: ignore[bad-return]
        """
        Sets the z-component of the vector.
        :param value: The new value for the z-component.
        :return: None
        """
        self['z'] = value

    @override
    @property
    def t(self) -> Tt:
        """
        Returns the time component of the vector.
        :return: Tt.
        """
        t_value = super().t
        if t_value.ndim == 1 and len(t_value) == 1:
            return t_value[0]
        elif t_value.ndim == 0:
            return t_value[()]
        else:
            return t_value

    @t.setter
    def t(self, value: Tt) -> None:  # type: ignore[bad-return]
        """
        Sets the time component of the vector.
        :param value: The new value for the time component.
        :return: None
        """
        self['t'] = value

    @override
    @property
    def tau(self) -> Tt:
        """
        Returns the proper time of the vector.
        :return: Tt.
        """
        tau_value = super().tau
        if tau_value.ndim == 1 and len(tau_value) == 1:
            return tau_value[0]
        elif tau_value.ndim == 0:
            return tau_value[()]
        else:
            return tau_value

    @tau.setter
    def tau(self, value: Tt) -> None:  # type: ignore[bad-return]
        """
        Sets the proper time of the vector.
        :param value: The new value for the proper time.
        :return: None
        """
        self['tau'] = value

    @property
    def t_tau(self) -> Tt:
        """
        Returns the temporal component of the vector.
        :return: Tt.
        """
        if self.temporal_component_type == 't':
            return self.t
        elif self.temporal_component_type == 'tau':
            return self.tau
        else:
            raise ValueError(f"Invalid fourth component: '{self.temporal_component_type}'")

    @t_tau.setter
    def t_tau(self, value: Tt) -> None:  # type: ignore[bad-return]
        """
        Sets the temporal component of the vector.
        :param value: Tt.
        :return: None.
        """
        self[self.temporal_component_type] = value

    @property
    def xy(self) -> tuple[Tx, Ty]:
        """
        Returns a tuple containing the x- and y-components of the vector.
        :return: tuple[Tx, Ty].
        """
        return self.x, self.y

    @property
    def xz(self) -> tuple[Tx, Tz]:
        """
        Returns a tuple containing the x- and z-components of the vector.
        :return: tuple[Tx, Tz].
        """
        return self.x, self.z

    @property
    def yz(self) -> tuple[Ty, Tz]:
        """
        Returns a tuple containing the y- and z-components of the vector.
        :return: tuple[Ty, Tz].
        """
        return self.y, self.z

    @property
    def xyz(self) -> tuple[Tx, Ty, Tz]:
        """
        Returns a tuple containing the x-, y-, and z-components of the vector.
        :return: tuple[Tx, Ty, Tz].
        """
        return self.x, self.y, self.z


# noinspection DuplicatedCode,overloads,bad-assignment
class Vector4int(Vector4[*tuple[int, int, int, int]]):
    """
    A 4-dimensional integer vector class.
    Equivalent to :py:class:`Vector4[int, int, int, int]`.
    """

    @overload
    def __new__(cls, x: int = 0, y: int = 0, z: int = 0, t: int = 0, /, proper: bool = False) -> Vector4int: ...
    @overload
    def __new__(cls, values: tuple[int, int, int, int] = (0, 0, 0, 0), /, proper: bool = False) -> Vector4int: ...
    @overload
    def __new__(cls, vector: VectorNumpy4D | np.ndarray[tuple[int, int] | tuple[int], IntDType] = np.array((0, 0, 0, 0), dtype=integer), /, proper: bool = False) -> Vector4int: ...

    # noinspection bad-return
    def __new__(cls, x: VectorNumpy4D | np.ndarray[tuple[int, int] | tuple[int], IntDType] | tuple[int, int, int, int] | int = 0, y: int = 0, z: int = 0, t: int = 0, /, proper: bool = False) -> Vector4int:
        """
        Creates a new :py:class:`Vector4int` instance with the given components.

        Unspecified components default to 0.
        :param x: x-component.
        :param y: y-component.
        :param z: z-component.
        :param t: time-component.
        :returns: :py:class:`Vector4int` === :py:class:`Vector4[int, int, int, int]`.
        """
        return super().__new__(cls, x, y, z, t, proper=proper)


# noinspection DuplicatedCode,overloads
class Vector4float(Vector4[*tuple[FloatType, FloatType, FloatType, FloatType]]):
    """
    A 4-dimensional float vector class.
    Equivalent to :py:class:`Vector4[FloatType, FloatType, FloatType, FloatType]`.
    """

    @overload
    def __new__(cls, x: FloatType = 0.0, y: FloatType = 0.0, z: FloatType = 0.0, t: FloatType = 0.0, /, proper: bool = False) -> Vector4float: ...
    @overload
    def __new__(cls, values: tuple[FloatType, FloatType, FloatType, FloatType] = (0.0, 0.0, 0.0, 0.0), /, proper: bool = False) -> Vector4float: ...
    @overload
    def __new__(cls, vector: VectorNumpy4D | np.ndarray[tuple[int, int] | tuple[int], FloatDType] = np.array((0., 0., 0., 0.), dtype=floating), /, proper: bool = False) -> Vector4float: ...

    # noinspection bad-return
    def __new__(cls, x: VectorNumpy4D | np.ndarray[tuple[int, int] | tuple[int], FloatDType] | tuple[FloatType, FloatType, FloatType] | FloatType = 0.0, y: FloatType = 0.0, z: FloatType = 0.0, t: FloatType = 0.0, /, proper: bool = False) -> Vector4float:
        """
        Creates a new :py:class:`Vector4float` instance with the given components.

        Unspecified components default to 0.0.
        :param x: x-component.
        :param y: y-component.
        :param z: z-component.
        :param t: time-component.
        :returns: :py:class:`Vector4float` === :py:class:`Vector4[FloatType, FloatType, FloatType, FloatType]`.
        """
        return super().__new__(cls, x, y, z, t, proper=proper)


# noinspection DuplicatedCode,overloads
class Vector4float128(Vector4[*tuple[float128, float128, float128, float128]]):
    """
    A 4-dimensional np.float128 vector class.
    Equivalent to :py:class:`Vector4[float128, float128, float128, float128]`.
    """

    @overload
    def __new__(cls, x: float128 = float128(0.0), y: float128 = float128(0.0), z: float128 = float128(0.0), t: float128 = float128(0.0), /, proper: bool = False) -> Vector4float128: ...
    @overload
    def __new__(cls, values: tuple[float128, float128, float128, float128] = (float128(0.0), float128(0.0), float128(0.0), float128(0.0)), /, proper: bool = False) -> Vector4float128: ...
    @overload
    def __new__(cls, vector: VectorNumpy4D | np.ndarray[tuple[int, int] | tuple[int], FloatDType] = np.array((0., 0., 0., 0.), dtype=float128), /, proper: bool = False) -> Vector4float128: ...

    # noinspection bad-return
    def __new__(cls, x: VectorNumpy4D | np.ndarray[tuple[int, int] | tuple[int], FloatDType] | tuple[FloatType, FloatType, FloatType] | FloatType = float128(0.0), y: FloatType = float128(0.0), z: FloatType = float128(0.0), t: FloatType = float128(0.0), /, proper: bool = False) -> Vector4float128:
        """
        Creates a new :py:class:`Vector4float128` instance with the given components.

        Unspecified components default to 0.0.
        :param x: x-component.
        :param y: y-component.
        :param z: z-component.
        :param t: time-component.
        :returns: :py:class:`Vector4float128` === :py:class:`Vector4[float128, float128, float128, float128]`.
        """
        if not isinstance(x, float128):
            x = float128(x)
            if not isinstance(y, float128): y = float128(y)
            if not isinstance(z, float128): z = float128(z)
            if not isinstance(t, float128): t = float128(t)
        if isinstance(x, tuple):
            _x0 = x[0] if isinstance(x[0], float128) else float128(x[0])
            _x1 = x[1] if isinstance(x[1], float128) else float128(x[1])
            _x2 = x[2] if isinstance(x[2], float128) else float128(x[2])
            _x3 = x[3] if isinstance(x[3], float128) else float128(x[3])
            x = (_x0, _x1, _x2, _x3)
        if isinstance(x, np.ndarray):
            if x.dtype.fields:
                new_dtype = []
                for name in x.dtype.fields:  # type: ignore[pycharm:not-iterable]
                    new_dtype.append((name, float128))
                x = x.astype(dtype=new_dtype, copy=False)
            else:
                if not np.isdtype(x.dtype, float128):
                    x = x.astype(dtype=float128, copy=False)
        return super().__new__(cls, x, y, z, t, proper=proper)


# noinspection DuplicatedCode,overloads
class Momentum2[Tpx: ScalarType, Tpy: ScalarType](MomentumNumpy2D):
    """
    A 2-dimensional generic momentum vector class.
    """

    @overload
    def __new__(cls, px: Tpx, py: Tpy) -> Momentum2[Tpx, Tpy]: ...
    @overload
    def __new__(cls, values: tuple[Tpx, Tpy]) -> Momentum2[Tpx, Tpy]: ...
    @overload
    def __new__(cls, vector: MomentumNumpy2D | np.ndarray[tuple[int, int] | tuple[int], ScalarDType]) -> Momentum2[Tpx, Tpy]: ...

    # noinspection bad-return
    def __new__(cls, px: MomentumNumpy2D | np.ndarray[tuple[int, int] | tuple[int], ScalarDType] | tuple[Tpx, Tpy] | Tpx, py: Tpy | None = None) -> Momentum2[Tpx, Tpy]:
        """
        Creates a new generic :py:class:`Momentum3` instance with the given components.
        :param px: x-component
        :param py: y-component
        :returns: :py:class:`Momentum3[Tpx, Tpy]`
        """
        if isinstance(px, MomentumNumpy3D):
            _px, _py, _pz = px.x, px.y, px.z
            _px = _px[0] if _px.ndim else _px[()]
            _py = _py[0] if _py.ndim else _py[()]
            return super().__new__(cls, (_px, _py), dtype=[('px', type(_px)), ('py', type(_py))])
        elif isinstance(px, np.ndarray):
            if isinstance(py, np.ndarray):
                _px, _py = px, py
                _px = _px[0] if _px.ndim else _px[()]
                _py = _py[0] if _py.ndim else _py[()]
                return super().__new__(cls, (_px, _py), dtype=[('px', type(_px)), ('py', type(_py))])
            else:
                _px, _py, _pz = px[0], px[1], px[2]
                _px = _px[0] if _px.ndim else _px[()]
                _py = _py[0] if _py.ndim else _py[()]
                return super().__new__(cls, (_px, _py), dtype=[('px', type(_px)), ('py', type(_py))])
        elif isinstance(px, tuple):
            return super().__new__(cls, px, dtype=[('px', type(px[0])), ('py', type(px[1]))])
        else:
            return super().__new__(cls, (px, py), dtype=[('px', type(px)), ('py', type(py))])

    @property
    def x(self) -> Tpx:
        """
        Returns the x-component of the vector.
        :return: Tpx
        """
        return super().x

    @x.setter
    def x(self, value: Tpx) -> None:
        """
        Sets the x-component of the vector.
        :param value: The new value for the x-component.
        :return: None
        """
        self['px'] = value

    @property
    def y(self) -> Tpy:
        """
        Returns the y-component of the vector.
        :return: Tpy
        """
        return super().y

    @y.setter
    def y(self, value: Tpy) -> None:
        """
        Sets the y-component of the vector.
        :param value: The new value for the y-component.
        :return: None
        """
        self['py'] = value

    @property
    def xy(self) -> tuple[Tpx, Tpy]:
        """
        Returns a tuple containing the x- and y-components of the vector.
        :return: tuple[Tpx, Tpy]
        """
        return self.x, self.y


# noinspection DuplicatedCode,overloads
class Momentum3[Tpx: ScalarType, Tpy: ScalarType, Tpz: ScalarType](MomentumNumpy3D):
    """
    A 3-dimensional generic momentum vector class.
    """

    @overload
    def __new__(cls, px: Tpx, py: Tpy, pz: Tpz) -> Momentum3[Tpx, Tpy, Tpz]: ...
    @overload
    def __new__(cls, values: tuple[Tpx, Tpy, Tpz]) -> Momentum3[Tpx, Tpy, Tpz]: ...
    @overload
    def __new__(cls, vector: MomentumNumpy3D | np.ndarray[tuple[int, int] | tuple[int], ScalarDType]) -> Momentum3[Tpx, Tpy, Tpz]: ...

    # noinspection bad-return
    def __new__(cls, px: MomentumNumpy3D | np.ndarray[tuple[int, int] | tuple[int], ScalarDType] | tuple[Tpx, Tpy, Tpz] | Tpx, py: Tpy | None = None, pz: Tpz | None = None) -> Momentum3[Tpx, Tpy, Tpz]:
        """
        Creates a new generic :py:class:`Momentum3` instance with the given components.
        :param px: x-component
        :param py: y-component
        :param pz: z-component
        :returns: :py:class:`Momentum3[Tpx, Tpy, Tpz]`
        """
        if isinstance(px, MomentumNumpy3D):
            _px, _py, _pz = px.x, px.y, px.z
            _px = _px[0] if _px.ndim else _px[()]
            _py = _py[0] if _py.ndim else _py[()]
            _pz = _pz[0] if _pz.ndim else _pz[()]
            return super().__new__(cls, (_px, _py, _pz), dtype=[('px', type(_px)), ('py', type(_py)), ('pz', type(_pz))])
        elif isinstance(px, np.ndarray):
            if isinstance(py, np.ndarray) and isinstance(pz, np.ndarray):
                _px, _py, _pz = px, py, pz
                _px = _px[0] if _px.ndim else _px[()]
                _py = _py[0] if _py.ndim else _py[()]
                _pz = _pz[0] if _pz.ndim else _pz[()]
                return super().__new__(cls, (_px, _py, _pz), dtype=[('px', type(_px)), ('py', type(_py)), ('pz', type(_pz))])
            else:
                _px, _py, _pz = px[0], px[1], px[2]
                _px = _px[0] if _px.ndim else _px[()]
                _py = _py[0] if _py.ndim else _py[()]
                _pz = _pz[0] if _pz.ndim else _pz[()]
                return super().__new__(cls, (_px, _py, _pz), dtype=[('px', type(_px)), ('py', type(_py)), ('pz', type(_pz))])
        elif isinstance(px, tuple):
            return super().__new__(cls, px, dtype=[('px', type(px[0])), ('py', type(px[1])), ('pz', type(px[2]))])
        else:
            return super().__new__(cls, (px, py, pz), dtype=[('px', type(px)), ('py', type(py)), ('pz', type(pz))])

    @override
    @property
    def x(self) -> Tpx:
        """
        Returns the x-component of the vector.
        :return: Tpx
        """
        x_value = super().x
        if x_value.ndim == 1 and len(x_value) == 1:
            return x_value[0]
        elif x_value.ndim == 0:
            return x_value[()]
        else:
            return x_value

    @x.setter
    def x(self, value: Tpx) -> None:
        """
        Sets the x-component of the vector.
        :param value: The new value for the x-component.
        :return: None
        """
        self['px'] = value

    @override
    @property
    def y(self) -> Tpy:
        """
        Returns the y-component of the vector.
        :return: Tpy
        """
        y_value = super().y
        if y_value.ndim == 1 and len(y_value) == 1:
            return y_value[0]
        elif y_value.ndim == 0:
            return y_value[()]
        else:
            return y_value

    @y.setter
    def y(self, value: Tpy) -> None:
        """
        Sets the y-component of the vector.
        :param value: The new value for the y-component.
        :return: None
        """
        self['y'] = value

    @override
    @property
    def z(self) -> Tpz:
        """
        Returns the z-component of the vector.
        :return: Tpz
        """
        z_value = super().z
        if z_value.ndim == 1 and len(z_value) == 1:
            return z_value[0]
        elif z_value.ndim == 0:
            return z_value[()]
        else:
            return z_value

    @z.setter
    def z(self, value: Tpz) -> None:
        """
        Sets the z-component of the vector.
        :param value: The new value for the z-component.
        :return: None
        """
        self['pz'] = value

    @property
    def xy(self) -> tuple[Tpx, Tpy]:
        """
        Returns a tuple containing the x- and y-components of the vector.
        :return: tuple[Tpx, Tpy]
        """
        return self.x, self.y

    @property
    def xz(self) -> tuple[Tpx, Tpz]:
        """
        Returns a tuple containing the x- and z-components of the vector.
        :return: tuple[Tpx, Tpz]
        """
        return self.x, self.z

    @property
    def yz(self) -> tuple[Tpy, Tpz]:
        """
        Returns a tuple containing the y- and z-components of the vector.
        :return: tuple[Tpy, Tpz]
        """
        return self.y, self.z

    @property
    def xyz(self) -> tuple[Tpx, Tpy, Tpz]:
        """
        Returns a tuple containing the x-, y-, and z-components of the vector.
        :return: tuple[Tpx, Tpy, Tpz]
        """
        return self.x, self.y, self.z


# noinspection DuplicatedCode,overloads,unresolved-references
class Momentum4[Tpx: ScalarType, Tpy: ScalarType, Tpz: ScalarType, Te: ScalarType](MomentumNumpy4D):
    """
    A 4-dimensional generic momentum vector class.
    """

    @overload
    def __new__(cls, px: Tpx, py: Tpy, pz: Tpz, e: Te, /, proper: bool = False) -> Momentum4[Tpx, Tpy, Tpz, Te]: ...
    @overload
    def __new__(cls, values: tuple[Tpx, Tpy, Tpz, Te], /, proper: bool = False) -> Momentum4[Tpx, Tpy, Tpz, Te]: ...
    @overload
    def __new__(cls, vector: MomentumNumpy4D | np.ndarray[tuple[int, int] | tuple[int], ScalarDType], /, proper: bool = False) -> Momentum4[Tpx, Tpy, Tpz, Te]: ...

    # noinspection bad-return
    def __new__(cls, px: VectorNumpy4D | np.ndarray[tuple[int, int] | tuple[int], ScalarDType] | tuple[Tpx, Tpy, Tpz, Te] | Tpx, py: Tpy, pz: Tpz, e: Te, /, proper: bool = False) -> Vector4[Tpx, Tpy, Tpz, Te]:
        """
        | Creates a new generic :py:class:`Momentum4` instance with the given components.
        | --------------------------------------------------------------------------------------------------------------
        | The fourth component type is determined based on the ``proper`` parameter.
        | If ``proper`` is set to ``True``, then the energy-component is rest mass (*'m'*).
        | If ``proper`` is set to ``False``, then the energy-component is total energy (*'e'*).
        :param px: x-component.
        :param py: y-component.
        :param pz: z-component.
        :param e: energy-component.
        :param proper: True indicates the fourth component is rest mass, False indicates it is total energy.
        :returns: :py:class:`Momentum4[Tpx, Tpy, Tpz, Te]`.
        """
        if proper:
            fourth_component = 'm'
        else:
            fourth_component = 'e'

        if isinstance(px, VectorNumpy4D):
            _px, _py, _pz, _e = px.x, px.y, px.z, getattr(px, fourth_component)
            _px = _px[0] if _px.ndim else _px[()]
            _py = _py[0] if _py.ndim else _py[()]
            _pz = _pz[0] if _pz.ndim else _pz[()]
            _e = _e[0] if _e.ndim else _e[()]
            new_instance = super().__new__(cls, (_px, _py, _pz, _e), dtype=[('px', type(_px)), ('py', type(_py)), ('pz', type(_pz)), (fourth_component, type(_e))])
        elif isinstance(px, np.ndarray):
            if isinstance(py, np.ndarray) and isinstance(pz, np.ndarray) and isinstance(e, np.ndarray):
                _px, _py, _pz, _e = px, py, pz, e
                _px = _px[0] if _px.ndim else _px[()]
                _py = _py[0] if _py.ndim else _py[()]
                _pz = _pz[0] if _pz.ndim else _pz[()]
                _e = _e[0] if _e.ndim else _e[()]
                new_instance = super().__new__(cls, (_px, _py, _pz, _e), dtype=[('px', type(_px)), ('py', type(_py)), ('pz', type(_pz)), (fourth_component, type(_e))])
            else:
                _px, _py, _pz, _e = px[0], px[1], px[2], px[3]
                _px = _px[0] if _px.ndim else _px[()]
                _py = _py[0] if _py.ndim else _py[()]
                _pz = _pz[0] if _pz.ndim else _pz[()]
                _e = _e[0] if _e.ndim else _e[()]
                new_instance = super().__new__(cls, (_px, _py, _pz, _e), dtype=[('px', type(_px)), ('py', type(_py)), ('pz', type(_pz)), (fourth_component, type(_e))])
        elif isinstance(px, tuple):
            new_instance = super().__new__(cls, px, dtype=[('px', type(px[0])), ('py', type(px[1])), ('pz', type(px[2])), (fourth_component, type(px[3]))])
        else:
            new_instance = super().__new__(cls, (px, py, pz, e), dtype=[('px', type(px)), ('py', type(py)), ('pz', type(pz)), (fourth_component, type(e))])

        new_instance._fourth_component = fourth_component
        return new_instance

    @property
    def energy_component_type(self) -> Literal['e', 'm']:
        return self._fourth_component  # type: ignore[bad-return]

    @override
    @property
    def x(self) -> Tpx:
        """
        Returns the x-component of the vector.
        :return: Tpx.
        """
        x_value = super().x
        if x_value.ndim == 1 and len(x_value) == 1:
            return x_value[0]
        elif x_value.ndim == 0:
            return x_value[()]
        else:
            return x_value

    @x.setter
    def x(self, value: Tpx) -> None:  # type: ignore[bad-return]
        """
        Sets the x-component of the vector.
        :param value: The new value for the x-component.
        :return: None.
        """
        self['px'] = value

    @override
    @property
    def y(self) -> Tpy:
        """
        Returns the y-component of the vector.
        :return: Tpy.
        """
        y_value = super().y
        if y_value.ndim == 1 and len(y_value) == 1:
            return y_value[0]
        elif y_value.ndim == 0:
            return y_value[()]
        else:
            return y_value

    @y.setter
    def y(self, value: Tpy) -> None:  # type: ignore[bad-return]
        """
        Sets the y-component of the vector.
        :param value: The new value for the y-component.
        :return: None.
        """
        self['y'] = value

    @override
    @property
    def z(self) -> Tpz:
        """
        Returns the z-component of the vector.
        :return: Tpz.
        """
        z_value = super().z
        if z_value.ndim == 1 and len(z_value) == 1:
            return z_value[0]
        elif z_value.ndim == 0:
            return z_value[()]
        else:
            return z_value

    @z.setter
    def z(self, value: Tpz) -> None:  # type: ignore[bad-return]
        """
        Sets the z-component of the vector.
        :param value: The new value for the z-component.
        :return: None.
        """
        self['pz'] = value

    @override
    @property
    def m(self) -> Te:
        """
        Returns the rest mass of the vector.
        :return: Te.
        """
        m_value = super().m
        if m_value.ndim == 1 and len(m_value) == 1:
            return m_value[0]
        elif m_value.ndim == 0:
            return m_value[()]
        else:
            return m_value

    @m.setter
    def m(self, value: Te) -> None:  # type: ignore[bad-return]
        """
        Sets the rest mass of the vector.
        :param value: the new value for the rest mass.
        :return: None.
        """
        if self.energy_component_type == 'e':
            self['e'] = np.sqrt(np.power(value, 2) + self.p2)
        elif self.energy_component_type == 'm':
            self['m'] = value
        else:
            raise ValueError("Invalid energy component type")

    @override
    @property
    def e(self) -> Te:
        """
        Returns the total energy of the vector.
        :return: Te.
        """
        e_value = super().e
        if e_value.ndim == 1 and len(e_value) == 1:
            return e_value[0]
        elif e_value.ndim == 0:
            return e_value[()]
        else:
            return e_value

    @e.setter
    def e(self, value: Te) -> None:  # type: ignore[bad-return]
        """
        Sets the total energy of the vector.
        :param value: The new value for the total energy.
        :return: None.
        """
        if self.energy_component_type == 'e':
            self['e'] = value
        elif self.energy_component_type == 'm':
            self['m'] = np.sqrt(np.power(value, 2) - self.p2)
        else:
            raise ValueError("Invalid energy component type")

    @property
    def e_m(self) -> Te:
        """
        Returns the energy component of the vector.
        :return: Te.
        """
        if self.energy_component_type == 'e':
            return self.e
        elif self.energy_component_type == 'm':
            return self.m
        else:
            raise ValueError(f"Invalid fourth component: {self.energy_component_type}")

    @e_m.setter
    def e_m(self, value: Te) -> None:  # type: ignore[bad-return]
        """
        Sets the energy component of the vector.
        :param value: the new energy component value.
        :return: None.
        """
        self[self.energy_component_type] = value

    @property
    def xy(self) -> tuple[Tpx, Tpy]:
        """
        Returns a tuple containing the x- and y-components of the vector.
        :return: tuple[Tpx, Tpy].
        """
        return self.x, self.y

    @property
    def xz(self) -> tuple[Tpx, Tpz]:
        """
        Returns a tuple containing the x- and z-components of the vector.
        :return: tuple[Tpx, Tpz].
        """
        return self.x, self.z

    @property
    def yz(self) -> tuple[Tpy, Tpz]:
        """
        Returns a tuple containing the y- and z-components of the vector.
        :return: tuple[Tpy, Tpz].
        """
        return self.y, self.z

    @property
    def xyz(self) -> tuple[Tpx, Tpy, Tpz]:
        """
        Returns a tuple containing the x-, y-, and z-components of the vector.
        :return: tuple[Tpx, Tpy, Tpz].
        """
        return self.x, self.y, self.z


# noinspection DuplicatedCode,overloads
class Momentum4float(Momentum4[*tuple[FloatType, FloatType, FloatType, FloatType]]):
    """
    A 4-dimensional float momentum vector class.
    Equivalent to :py:class:`Momentum4[float, float, float, float]`.
    """

    @overload
    def __new__(cls, px: FloatType = 0.0, py: FloatType = 0.0, pz: FloatType = 0.0, e: FloatType = 0.0, /, proper: bool = False) -> Momentum4float: ...
    @overload
    def __new__(cls, values: tuple[FloatType, FloatType, FloatType, FloatType] = (0.0, 0.0, 0.0, 0.0), /, proper: bool = False) -> Momentum4float: ...
    @overload
    def __new__(cls, vector: MomentumNumpy4D | np.ndarray[tuple[int, int] | tuple[int], FloatDType] = np.array((0., 0., 0., 0.), dtype=floating), /, proper: bool = False) -> Momentum4float: ...

    # noinspection bad-return
    def __new__(cls, px: MomentumNumpy4D | np.ndarray[tuple[int, int] | tuple[int], FloatDType] | tuple[FloatType, FloatType, FloatType] | FloatType = 0.0, py: FloatType = 0.0, pz: FloatType = 0.0, e: FloatType = 0.0, /, proper: bool = False) -> Momentum4float:
        """
        Creates a new :py:class:`Momentum4float` instance with the given components.

        Unspecified components default to 0.0.
        :param px: x-component.
        :param py: y-component.
        :param pz: z-component.
        :param e: time-component.
        :returns: :py:class:`Momentum4float` === :py:class:`Momentum4[float, float, float, float]`.
        """
        return super().__new__(cls, px, py, pz, e, proper=proper)


# noinspection DuplicatedCode,overloads
class Momentum4float128(Momentum4[*tuple[float128, float128, float128, float128]]):
    """
    A 4-dimensional float momentum vector class.
    Equivalent to :py:class:`Momentum4[float128, float128, float128, float128]`.
    """

    @overload
    def __new__(cls, px: FloatType = float128(0.0), py: FloatType = float128(0.0), pz: FloatType = float128(0.0), e: FloatType = float128(0.0), /, proper: bool = False) -> Momentum4float128: ...
    @overload
    def __new__(cls, values: tuple[FloatType, FloatType, FloatType, FloatType] = (float128(0.0), float128(0.0), float128(0.0), float128(0.0)), /, proper: bool = False) -> Momentum4float128: ...
    @overload
    def __new__(cls, vector: MomentumNumpy4D | np.ndarray[tuple[int, int] | tuple[int], FloatDType] = np.array((0., 0., 0., 0.), dtype=float128), /, proper: bool = False) -> Momentum4float128: ...

    # noinspection bad-return
    def __new__(cls, px: MomentumNumpy4D | np.ndarray[tuple[int, int] | tuple[int], FloatDType] | tuple[FloatType, FloatType, FloatType] | FloatType = float128(0.0), py: FloatType = float128(0.0), pz: FloatType = float128(0.0), e: FloatType = float128(0.0), /, proper: bool = False) -> Momentum4float128:
        """
        Creates a new :py:class:`Momentum4float128` instance with the given components.

        Unspecified components default to 0.0.
        :param px: x-component.
        :param py: y-component.
        :param pz: z-component.
        :param e: time-component.
        :returns: :py:class:`Momentum4float128` === :py:class:`Momentum4[float128, float128, float128, float128]`.
        """
        if not isinstance(px, float128):
            px = float128(px)
            if not isinstance(py, float128): py = float128(py)
            if not isinstance(pz, float128): pz = float128(pz)
            if not isinstance(e, float128): e = float128(e)
        if isinstance(px, tuple):
            _px0 = px[0] if isinstance(px[0], float128) else float128(px[0])
            _px1 = px[1] if isinstance(px[1], float128) else float128(px[1])
            _px2 = px[2] if isinstance(px[2], float128) else float128(px[2])
            _px3 = px[3] if isinstance(px[3], float128) else float128(px[3])
            px = (_px0, _px1, _px2, _px3)
        if isinstance(px, np.ndarray):
            if px.dtype.fields:
                new_dtype = []
                for name in px.dtype.fields:  # type: ignore[pycharm:not-iterable]
                    new_dtype.append((name, float128))
                px = px.astype(dtype=new_dtype, copy=False)
            else:
                if not np.isdtype(px.dtype, float128):
                    px = px.astype(dtype=float128, copy=False)
        return super().__new__(cls, px, py, pz, e, proper=proper)
