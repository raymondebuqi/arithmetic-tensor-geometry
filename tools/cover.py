# SPDX-License-Identifier: 0BSD
"""Regenerate the vector cover plate with Python and ReportLab."""

from math import pi, cos, sin
from pathlib import Path
from shutil import copyfile
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

root = Path(__file__).resolve().parents[1]
plate = root / "src" / "plate.pdf"
c = canvas.Canvas(str(plate), pagesize=(410, 272), pageCompression=1, invariant=1)
c.setAuthor("gpt 6.3 Astra")
c.setTitle("Supporting lines of an equilateral triangle")
c.translate(205, 126)
p = [(86 * cos(t), 86 * sin(t)) for t in [pi / 2, 7 * pi / 6, -pi / 6]]
path = c.beginPath()
path.rect(-205, -126, 410, 272)
c.clipPath(path, stroke=0)


def line(a, b, h, t):
    c.setStrokeColor(HexColor(h))
    c.setLineWidth(t)
    c.line(*a, *b)


for i in range(60):
    a = i * pi / 30
    u = (cos(a), sin(a))
    x, y = max(p, key=lambda q: q[0] * u[0] + q[1] * u[1])
    line(
        (x + 350 * u[1], y - 350 * u[0]),
        (x - 350 * u[1], y + 350 * u[0]),
        "#B8D6D3" if i % 5 else "#78AAA8",
        0.44 if i % 5 else 0.62,
    )
for i, (x, y) in enumerate(p):
    line((x, y), p[(i + 1) % 3], "#006E70", 1.45)
    line((x, y), (0, 0), "#A34526", 0.78)
for x, y in p + [(0, 0)]:
    c.setFillColor(HexColor("#A34526" if (x, y) == (0, 0) else "#172C40"))
    c.circle(x, y, 3.4, fill=1, stroke=0)
c.showPage()
c.save()
copyfile(plate, root / "zh" / "src" / "plate.pdf")
