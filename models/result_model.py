from PySide6.QtCore import QAbstractListModel

from models.point_set import PointSet


class ResultModel:
    def __init__(self):
        super().__init__()
        self.results: dict[str, list[PointSet]]