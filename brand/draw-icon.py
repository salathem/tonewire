#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 The Tonewire authors
"""Draws the Tonewire icon: a network cable that becomes a sound wave.

    python3 draw-icon.py        writes icon.svg and icon-small.svg next to this file

Only straight lines and arcs of circles. icon-small.svg is for 32 pixels and less.
"""
import math
import pathlib

ORANGE, INK, YELLOW, SHADOW = "#ff6238", "#1d0d0a", "#ffd447", "#a92f12"


def cable(circles, start=-90, end=1114):
    """A line from left to right around these circles (x, y, radius, turn). turn 1: clockwise."""
    level = circles[0][1] - circles[0][2]
    position, touch = (start, level), (circles[0][0], level)
    path, length = f"M{start} {level:g}", 0.0
    for i, (x, y, radius, turn) in enumerate(circles):
        path += f"L{touch[0]:.1f} {touch[1]:.1f}"
        length += math.dist(position, touch)
        if i + 1 < len(circles):
            nx, ny, nradius, _ = circles[i + 1]
            # The line that touches both circles and crosses between them.
            angle = math.atan2(ny - y, nx - x) + turn * math.asin((radius + nradius) / math.dist((x, y), (nx, ny)))
            side = (math.sin(angle) * turn, -math.cos(angle) * turn)
            leave = (x + radius * side[0], y + radius * side[1])
            following = (nx - nradius * side[0], ny - nradius * side[1])
        else:
            leave, following = (x, y - radius), None
        swept = (math.atan2(leave[1] - y, leave[0] - x) - math.atan2(touch[1] - y, touch[0] - x)) * turn % math.tau
        path += f"A{radius} {radius} 0 {int(swept > math.pi)} {int(turn > 0)} {leave[0]:.1f} {leave[1]:.1f}"
        length += radius * swept
        position, touch = leave, following
    return path + f"L{end} {level:g}", length + end - position[0]


def wave(outer, dip, top):
    """Both halves are the same, mirrored. Each is (x, y, radius)."""
    return cable([(*outer, 1), (*dip, -1), (*top, 1),
                  (1024 - dip[0], *dip[1:], -1), (1024 - outer[0], *outer[1:], 1)])


def icon(line, width, shadow=None, dot=0, distance=1):
    path, length = line

    def stroke(color, size, more=""):
        return (f'<path d="{path}" fill="none" stroke="{color}" stroke-width="{size}" '
                f'stroke-linecap="round" stroke-linejoin="round"{more}/>')

    parts = []
    if shadow:
        parts.append(stroke(SHADOW, width, f' transform="translate({shadow[0]} {shadow[1]})"'))
    parts.append(stroke(INK, width))
    if dot:
        # One dot lies exactly at the top, so that both halves look the same.
        parts.append(stroke(YELLOW, dot, f' stroke-dasharray="0.1 {distance - 0.1:.1f}" '
                                         f'stroke-dashoffset="{-(length / 2 % distance):.2f}"'))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">'
            '<defs><clipPath id="plate"><rect width="1024" height="1024" rx="230"/></clipPath></defs>'
            f'<g clip-path="url(#plate)"><rect width="1024" height="1024" fill="{ORANGE}"/>'
            + "".join(parts) + "</g></svg>\n")


here = pathlib.Path(__file__).parent
here.joinpath("icon.svg").write_text(icon(
    wave((138, 598, 78), (318, 686, 88), (512, 296, 88)), 106, shadow=(24, 34), dot=35, distance=79))
here.joinpath("icon-small.svg").write_text(icon(
    wave((36, 590, 96), (262, 668, 108), (512, 330, 108)), 132))
