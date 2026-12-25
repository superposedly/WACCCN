"""Run from the repository root with python -m examples.demo."""
from pathlib import Path

import numpy as np
from matplotlib.figure import Figure

from src.WACCCN.kernels.aniso.aniso_kernels import run_wv2_pixel
from src.WACCCN.wavelet.dwt.filters import wv22
from src.WACCCN.wavelet.dwt.transform import multi_level_dwt, multi_level_idwt


def main():
    out = Path("demo-output")
    out.mkdir(exist_ok=True)
    y, x = np.mgrid[:128, :128]
    image = np.cos(0.65 * x + 5 * np.sin(y / 19)) + 0.4 * np.cos(y / 6)
    grid = np.arange(16, 113, 8)
    xy = np.stack(np.meshgrid(grid, grid), axis=-1).reshape(-1, 2)

    levels, pads = multi_level_dwt(image, wv22, levels=2)
    recovered = multi_level_idwt(levels, wv22, pads)
    np.testing.assert_allclose(recovered, image, atol=1e-12, rtol=0)

    # Expand each detail band to the input pixel grid for spatial pooling.
    bands = []
    for i, j in [(0, 1), (1, 0), (1, 1)]:
        for scale, level in zip((2, 4), levels):
            bands.append(level[i, j].repeat(scale, 0).repeat(scale, 1))
    run_wv2_pixel(xy, None, *bands, out_path=out / "kernel.npz")
    with np.load(out / "kernel.npz") as data:
        edges, weights = data["edges"], data["kernel"]
    if not (len(weights) and np.all(np.isfinite(weights)) and
            np.all((weights >= 0) & (weights <= 1))):
        raise ValueError("Expected finite kernel weights between zero and one")
    np.testing.assert_equal(edges.shape, (1888, 2))
    np.testing.assert_equal(weights.shape, (len(edges),))
    center = len(xy) // 2
    selected = edges[:, 0] == center
    targets = xy[edges[selected, 1]]
    np.testing.assert_equal(len(targets), 12)
    np.savetxt(out / "spots.csv", xy, delimiter=",", fmt="%d", header="x,y", comments="")

    fig = Figure(figsize=(10, 3.3), layout="constrained")
    a, b, c = fig.subplots(1, 3)
    a.imshow(image, cmap="Purples")
    a.scatter(*xy.T, s=4, color="#ec8049")
    detail = np.hypot(np.hypot(bands[0], bands[2]), bands[4])
    b.imshow(detail, cmap="magma", interpolation="nearest")
    c.scatter(*xy.T, s=18, color="#dce2eb")
    points = c.scatter(*targets.T, c=weights[selected], cmap="viridis", s=230,
                       vmin=0, vmax=1)
    c.scatter(*xy[center], marker="*", s=260, color="#ec8049")
    c.set(xlim=(40, 88), ylim=(88, 40), aspect="equal")
    fig.colorbar(points, ax=c, shrink=0.8, label="Kernel weight")
    for ax, title in zip((a, b, c), ("Synthetic texture and spots",
                                     "Level 1 detail magnitude",
                                     "Outgoing weights (zoom)")):
        ax.set_title(title, fontsize=12, color="#24304a", pad=10)
        ax.set_axis_off()
    fig.savefig(out / "preview.png", dpi=130)
    print(f"Checks passed. {len(xy)} spots, {len(edges)} directed edges. See {out}/")


if __name__ == "__main__":
    main()
