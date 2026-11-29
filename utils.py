from collections.abc import Sequence
import numpy as np

type ScalarNumberType = bool | int | float | complex | np.bool | np.integer | np.floating | np.complexfloating


def str_consists(test_str: str, comp_str: Sequence[str] | str) -> bool:
    if isinstance(comp_str, str):
        return all(char in comp_str for char in test_str)
    else:
        comparisons = []
        for substr in comp_str:
            if test_str.count(substr) == 0:
                comparisons.append(False)
            else:
                comparisons.append(True)
                test_str = test_str.replace(substr, "")
        return all(comparisons)
