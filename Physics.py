import numpy as np
import awkward as ak


if __name__ == "__main__":
    ak_array = ak.Array([
        [{"x": 0, "y": 0, "z": 0}]
    ])

    np_array: np.ndarray = ak_array.to_numpy()
    np_array['y'] = 1.5

    test_np_array = np.array([0, 0, 0], dtype=[('x', np.float64), ('y', np.float64), ('z', np.float64)])
    print(test_np_array.dtype.fields)
    assert test_np_array.dtype.names is not None
    for name in test_np_array.dtype.names:
        print(test_np_array[name].dtype)
        if np.isdtype(test_np_array[name].dtype, np.float64):
            print("It worked!")

    print(np.array([0, 1, 0], dtype=np.int64).dtype.fields)
    print(np_array.base, np_array.dtype)