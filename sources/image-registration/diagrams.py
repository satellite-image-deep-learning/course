"""Run with %run -i diagrams.py after the registration notebook to plot chapter figures."""
from pathlib import Path
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import numpy as np

output = Path("registration-figures")
output.mkdir(exist_ok=True)
ink, mint, gold = "#123244", "#66ffed", "#ffcc55"
outline = [pe.Stroke(linewidth=3.2, foreground=ink), pe.Normal()]


def canvas(n, width, height):
    fig, axes = plt.subplots(1, n, figsize=(width, height), layout="constrained")
    return fig, np.atleast_1d(axes)


def panel(ax, title, image=None):
    if image is not None:
        ax.imshow(image, cmap="gray", vmin=0, vmax=255)
    ax.axis("off")
    ax.set_title(title, pad=8, fontsize=13, color=ink, weight="semibold")


def save(fig, name):
    fig.savefig(output / name, facecolor="white", dpi=140, bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)


def points(ax, locations):
    for i, (x, y) in enumerate(locations, 1):
        ax.plot(x, y, marker="+", markersize=13, mew=2, color=gold, path_effects=outline)
        ax.annotate(str(i), (x, y), xytext=(6, 6), textcoords="offset points",
                    color="white", fontsize=10, weight="bold",
                    bbox=dict(boxstyle="round,pad=.22", fc=ink, ec="none"))


# Use the same reference window for both rows. Warp before cropping so the
# corrected Sentinel-2 view can draw on pixels outside that window.
crop = np.s_[172:348, 80:320]
fig, axes = plt.subplots(2, 3, figsize=(12.7, 5.95), layout="constrained")
for row, label, correction in zip(axes, ["Before\nRegistration", "After\nRegistration"], [identity, phase]):
    satellite = warp(mov, correction, ref)
    comparison = overlay(mov, ref, correction)
    for ax, image in zip(row, [ref, satellite, comparison]):
        ax.imshow(image[crop])
        ax.axis("off")
    row[0].text(-0.045, 0.5, label, transform=row[0].transAxes, ha="right",
                va="center", fontsize=15, weight="bold", color=ink)
for ax, title in zip(axes[0], ["NAIP aerial photo", "Sentinel-2 satellite", "False-colour overlay"]):
    ax.set_title(title, pad=10, fontsize=15, weight="bold", color=ink)
save(fig, "road.jpg")

fig, axes = canvas(2, 10, 5.4)
for ax, title, image, xy in zip(axes, ["Moving  ·  Sentinel-2", "Fixed  ·  NAIP"],
                                [mov, ref], [picks, targets]):
    panel(ax, title, image)
    points(ax, xy)
save(fig, "ties.jpg")

fig, axes = canvas(5, 11, 2.5)
t = np.linspace(-1, 1, 70)
for j, (ax, title) in enumerate(zip(axes, ["Translation", "Similarity", "Affine", "Projective", "Local warp"])):
    panel(ax, title)
    ax.set(xlim=(-2, 2), ylim=(-2, 2), aspect="equal")
    ax.plot([-1, 1, 1, -1, -1], [-1, -1, 1, 1, -1], "--", lw=1.6, color="#9aabb2")
    for k in np.linspace(-1, 1, 5):
        z = 0*t + k
        for x, y in [(t, z), (z, t)]:
            gx, gy = [(x+.6, y+.48), (1.15*x-.45*y+.18, .45*x+1.15*y),
                    (1.18*x+.48*y, .84*y+.36), (x/(1+.36*y), y/(1+.36*y)),
                    (x+.34*np.cos(3*y), y+.25*np.sin(3*x))][j]
            ax.plot(gx, gy, color="#106f80", lw=2 if abs(k) == 1 else 1.1)
save(fig, "transforms.png")

fig, axes = canvas(1, 11, 5.9)
ax = axes[0]
panel(ax, "SIFT    /    Solid lines survive RANSAC    ·    Dashed lines are rejected", np.hstack([mov, ref]))
for rows, colour, style in [(np.flatnonzero(keep_rgb)[::44], mint, "-"), (np.flatnonzero(~keep_rgb), gold, "--")]:
    for i in rows:
        xy = np.stack([a_rgb[i], b_rgb[i] + [mov.shape[1], 0]])
        ax.plot(*xy.T, style, marker="o", ms=4, lw=1.7, color=colour, path_effects=outline)
save(fig, "matches.jpg")

fig, axes = plt.subplots(2, 1, figsize=(9, 8.4), layout="constrained")
for ax, title, image, xy in zip(axes, ["Moving  ·  Umbra radar", "Fixed  ·  Maxar optical"],
                               [sar, opt], [u[controls], v[controls]]):
    panel(ax, title, image)
    points(ax, xy)
save(fig, "radar.jpg")

fig, axes = canvas(3, 11, 3.8)
for ax, title, M in zip(axes, ["Grid only", "Manual affine", "XoFTR + RANSAC"],
                        [identity, manual_sar, learned_sar]):
    panel(ax, title, opt)
    start = move(M, u[test])
    ends = v[test]
    ax.quiver(*start.T, *(ends-start).T, angles="xy", scale_units="xy", scale=1,
              color=gold, edgecolor=ink, linewidth=.6, width=.008, headwidth=3.5)
    ax.scatter(*ends.T, s=18, color=mint, edgecolor=ink, linewidth=.8)
    ax.set(xlim=(490, 760), ylim=(270, 0))
save(fig, "residuals.jpg")

# Follow one labelled check through the transformations.
idx = 47
assert test[idx]
cx, cy = v[idx]
fig, axes = canvas(4, 12, 3.3)
for ax, title, M in zip(axes, ["RGB target", "Grid only", "Mutual information", "XoFTR + RANSAC"],
                        [None, identity, mi_sar, learned_sar]):
    image = opt if M is None else warp(sar, M, opt)
    panel(ax, title, image)
    ax.plot(cx, cy, marker="o", ms=13, mec=mint, mfc="none", mew=2, path_effects=outline)
    if M is not None:
        ax.plot(*move(M, u[idx]), marker="+", ms=11, mew=2, color=gold, path_effects=outline)
    ax.set(xlim=(cx-62, cx+62), ylim=(cy+62, cy-62))
save(fig, "check.jpg")
