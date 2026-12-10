"""Minimal lib_geo API."""

from dataclasses import dataclass
from math import cos, isfinite, sin


def _number(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError("expected a finite coordinate")
    try:
        if isfinite(value):
            return float(value)
    except OverflowError:
        pass
    raise ValueError("expected a finite coordinate")


@dataclass(frozen=True)
class Transform2D:
    source: str
    target: str
    angle_rad: float
    dx: float
    dy: float

    def __post_init__(self):
        if not all(isinstance(name, str) and name.strip() for name in (self.source, self.target)):
            raise ValueError("coordinate frames must be named")
        if self.source == self.target:
            raise ValueError("source and target frames must differ")
        for value in (self.angle_rad, self.dx, self.dy):
            _number(value)

    def apply(self, point, *, source: str) -> tuple[float, float]:
        if source != self.source:
            raise ValueError("coordinate-frame mismatch")
        x, y = map(_number, point)
        c, s = cos(self.angle_rad), sin(self.angle_rad)
        return (_number(c*x - s*y + self.dx), _number(s*x + c*y + self.dy))

    def inverse(self):
        c, s = cos(self.angle_rad), sin(self.angle_rad)
        return Transform2D(self.target, self.source, -self.angle_rad,
                           -c*self.dx - s*self.dy, s*self.dx - c*self.dy)

__all__ = ['Transform2D']
