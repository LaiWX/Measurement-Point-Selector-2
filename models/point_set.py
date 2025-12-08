from typing import Optional

from PySide6.QtCore import Signal
from pandas import DataFrame


class PointSet:
    def __init__(self, original_points: DataFrame):
        self._original_points: DataFrame = original_points
        self._sampling_points: Optional[DataFrame] = None
        self._is_sorted: bool = False
        self._parent_set: Optional[PointSet] = None
        self._name: Optional[str] = None

        self.dataChanged: Signal = Signal()

    def __str__(self) -> str:
        return (f"{self._name}" +
                " " + f"{len(self._original_points)}/{len(self._sampling_points)}" +
                f"{" 已排序" if self._is_sorted else ""}")

    def set_name(self, name: str):
        self._name = name

    def sort(self):
        return

def main():
    df = DataFrame([1,2,3])
    a = PointSet(df)
    print(str(a))

if __name__ == "__main__":
    main()