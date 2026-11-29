from numpy import dtype, integer, floating, complexfloating
from numpy.dtypes import BoolDType, Int8DType, Int16DType, Int32DType, Int64DType, UInt8DType, UInt16DType, UInt32DType, UInt64DType, Float16DType, Float32DType, Float64DType, Complex64DType, Complex128DType
from numpy import bool as np_bool
from numpy import int8, int16, int32, int64, uint8, uint16, uint32, uint64, float16, float32, float64, float96, float128, complex64, complex128, complex192, complex256

type BoolType = bool | np_bool
type IntType = int | int8 | int16 | int32 | int64
type UIntType = uint8 | uint16 | uint32 | uint64
type FloatType = float | float16 | float32 | float64 | float96 | float128
type ComplexType = complex | complex64 | complex128 | complex192 | complex256

type PyScalarType = bool | int | float | complex
type NumPyScalarType = np_bool | integer | floating | complexfloating

type ScalarType = BoolType | IntType | UIntType | FloatType | ComplexType

type Float96DType = dtype[float96]
type Float128DType = dtype[float128]
type Complex192DType = dtype[complex192]
type Complex256DType = dtype[complex256]

type IntDType = Int8DType | Int16DType | Int32DType | Int64DType
type UIntDType = UInt8DType | UInt16DType | UInt32DType | UInt64DType
type FloatDType = Float16DType | Float32DType | Float64DType | Float96DType | Float128DType
type ComplexDType = Complex64DType | Complex128DType | Complex192DType | Complex256DType

type ScalarDType = BoolDType | IntDType | UIntDType | FloatDType | ComplexDType
