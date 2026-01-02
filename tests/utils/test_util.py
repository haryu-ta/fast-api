import pytest
from app.utils.util import calcDevide


@pytest.mark.parametrize(
    "val1,val2,result,exception",
    [
        (10, 2, 5, False),
        (1, 1, 1, False),
        (3, -1, -3, False),
        (4, 0, 0, True),
    ],
)
def test_calcDevide(val1: int, val2: int, result: int, exception: bool):
    if exception:
        with pytest.raises(ValueError):
            calcDevide(val1, val2)
    else:
        assert calcDevide(val1, val2) == result
