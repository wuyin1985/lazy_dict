"""Lay out numbered badges and direction arrows for the bundled stroke data."""

from math import comb

import numpy as np
import shapely
from shapely import LineString, Polygon
from shapely.ops import substring

SIZE = 300
BADGE_RADIUS = 11
GRID = shapely.points([(x, y) for x in range(16, 285, 6) for y in range(16, 285, 6)])


def contours(path):
    tokens = iter(path.split())
    outlines, points = [], []
    for command in tokens:
        if command == "Z":
            outlines.append(points)
            points = []
            continue
        degree = {"M": 1, "L": 1, "Q": 2, "C": 3}[command]
        controls = [(float(next(tokens)), float(next(tokens))) for _ in range(degree)]
        if degree == 1:
            points.extend(controls)
        else:
            curve = [points[-1], *controls]
            for sample in range(1, 13):
                t = sample / 12
                weights = [comb(degree, i) * t**i * (1 - t)**(degree - i) for i in range(degree + 1)]
                points.append(tuple(sum(w * p[axis] for w, p in zip(weights, curve)) for axis in (0, 1)))
    return outlines


def label_candidates(stroke, median, ink, grid):
    distance = shapely.distance(stroke, grid)
    nearby = (distance >= BADGE_RADIUS + 5) & (distance <= 49)
    if not nearby.any():
        return []
    leaders = shapely.shortest_line(grid[nearby], stroke)
    coordinates = shapely.get_coordinates(leaders).reshape(-1, 2, 2)
    starts, ends = coordinates[:, 0], coordinates[:, 1]
    shortened_ends = ends + (starts - ends) * (3 / distance[nearby])[:, None]
    shortened = shapely.linestrings(np.stack((starts, shortened_ends), axis=1))
    visible = ~shapely.intersects(ink, shortened)
    early = median.interpolate(0.2, normalized=True)
    late = median.interpolate(0.9, normalized=True)
    endpoints = shapely.points(ends)
    proximity = np.minimum(shapely.distance(early, endpoints), shapely.distance(late, endpoints) + 8)
    scores = distance[nearby] + 0.6 * proximity
    return [leaders[i] for i in np.argsort(scores, kind="stable") if visible[i]]


def overview_labels(candidates):
    placed = {}
    for index in sorted(range(len(candidates)), key=lambda i: len(candidates[i])):
        for leader in candidates[index]:
            center = leader.interpolate(0)
            if all(
                center.distance(other_center) >= 2 * BADGE_RADIUS + 5
                and center.distance(other_line) >= BADGE_RADIUS + 3
                and other_center.distance(leader) >= BADGE_RADIUS + 3
                and not leader.intersects(other_line)
                for other_center, other_line in placed.values()
            ):
                placed[index] = center, leader
                break
        else:
            return []
    return [placed[i][1] for i in range(len(candidates))]


def overview_arrows(medians):
    placed, fractions = {}, {}
    for index in sorted(range(len(medians)), key=lambda i: medians[i].length):
        median = medians[index]
        for fraction in (82, 65, 94, 46):
            end = median.length * fraction / 100
            track = substring(median, max(end - 0.53 * median.length, end - 32), end)
            if all(track.distance(other) >= 6 for other in placed.values()):
                placed[index], fractions[index] = track, fraction
                break
        else:
            return []
    return [fractions[i] for i in range(len(medians))]


def coordinates_text(points):
    return " ".join(str(round(value)) for point in points for value in point)


def glyph_data(paths, medians):
    outlines = [contours(path) for path in paths]
    all_points = np.asarray([point for stroke in outlines for outline in stroke for point in outline])
    low, high = all_points.min(axis=0), all_points.max(axis=0)
    center = (low + high) / 2
    scale = 208 / (high - low).max()

    def normalize(points):
        return (np.asarray(points) - center) * (scale, -scale) + SIZE / 2

    strokes = [
        shapely.union_all([Polygon(normalize(outline)).buffer(0) for outline in stroke])
        for stroke in outlines
    ]
    tracks = [LineString(normalize(median)) for median in medians]
    ink = shapely.union_all(strokes)
    shapely.prepare(ink)
    clear = GRID[shapely.distance(ink, GRID) >= BADGE_RADIUS + 5]
    candidates = [label_candidates(stroke, track, ink, clear) for stroke, track in zip(strokes, tracks)]
    labels = overview_labels(candidates)
    arrows = overview_arrows(tracks) if labels else []
    lines = [f"{center[0]} {center[1]} {scale:.8f}"]
    for index, (path, stroke, track, options) in enumerate(zip(paths, strokes, tracks, candidates)):
        # Muted strokes can sit behind the badge when showing an enclosed stroke on its own.
        step_options = options or label_candidates(stroke, track, stroke, GRID)
        step = coordinates_text(step_options[0].coords) if step_options else ""
        fields = [path, coordinates_text(track.coords), step]
        if arrows:
            fields += [coordinates_text(labels[index].coords), str(arrows[index])]
        lines.append("\t".join(fields))
    return "\n".join(lines) + "\n"
