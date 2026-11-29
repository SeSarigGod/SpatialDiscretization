# import numpy as np
import awkward as ak
from vector import Array


if __name__ == "__main__":
    ak_array = ak.Array([
        [{"x": 0, "y": 1, "z": 0}]
    ])
    ak_vector = Array(ak_array)

    print(ak_vector)