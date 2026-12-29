"""CA Morphology - Game of Life as a Morphological Operator (single file).
Run:  python ca_project.py            (built-in image)
      python ca_project.py --image photo.png --no-show
"""
import argparse, json
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from scipy import ndimage

SQUARE = np.ones((3, 3), bool)
CROSS = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)
OUT = Path("outputs")


# ===== 1. IMAGE INPUT / CELL GRID =====
def load_input(path=None):
    if path:
        return plt.imread(path)
    img = np.zeros((48, 64))
    img[10:30, 6:24] = 1                                   # rectangle
    img[18:20, 24:38] = 1                                  # thin bridge
    y, x = np.ogrid[:48, :64]
    img[(y - 22) ** 2 + (x - 47) ** 2 <= 121] = 1          # disc
    img[18:21, 14:17] = 0                                  # hole
    img[36:44, 10:52] = 1                                  # bar
    for r, c in [(4, 30), (5, 52), (33, 3), (32, 58), (45, 60), (3, 8)]:
        img[r, c] = 1                                      # noise
    return img


# ===== 2. PREPROCESSING -> BINARY =====
def to_binary(data, threshold=0.5):
    scale = 255.0 if data.dtype == np.uint8 else 1.0
    data = data.astype(float) / scale
    if data.ndim == 3:
        data = data[..., :3] @ [0.299, 0.587, 0.114]
    return data > threshold


# ===== 3. MORPHOLOGICAL OPERATIONS (CA rules) =====
def neighbours(grid, se, reflect=False, centre=True):
    """One shifted copy of the grid per element of se (outside = 0)."""
    h, w = grid.shape
    cr, cc = se.shape[0] // 2, se.shape[1] // 2
    pad = max(cr, cc)
    big = np.pad(grid, pad)
    sign = -1 if reflect else 1
    offs = [(sign * (r - cr), sign * (c - cc)) for r, c in np.argwhere(se)]
    return np.stack([big[pad + r:pad + r + h, pad + c:pad + c + w]
                     for r, c in offs if centre or (r, c) != (0, 0)])


def erosion_step(g, se=SQUARE):
    return neighbours(g, se).all(axis=0)


def dilation_step(g, se=SQUARE):
    return neighbours(g, se, reflect=True).any(axis=0)


def opening(g, se=SQUARE, n=1):
    for _ in range(n):
        g = erosion_step(g, se)
    for _ in range(n):
        g = dilation_step(g, se)
    return g


# ===== 4. GAME OF LIFE SIMULATION =====
def life_step(g, birth=(3,), survive=(2, 3), se=SQUARE):
    """Default is Conway's B3/S23."""
    count = neighbours(g, se, centre=False).sum(axis=0)
    return (~g & np.isin(count, birth)) | (g & np.isin(count, survive))


def simulate(g, generations=30):
    history = [g]
    for _ in range(generations):
        history.append(life_step(history[-1]))
    return history


def density_experiment(densities=(0.1, 0.3, 0.5), runs=20, generations=30):
    """Mean share of live cells per generation over several random grids."""
    rng = np.random.default_rng(1)
    return {str(d): np.mean([[100 * s.mean() for s in simulate(rng.random((48, 64)) < d, generations)]
                             for _ in range(runs)], axis=0).tolist() for d in densities}


# ===== 5. VERIFICATION AND VALIDATION =====
def loop_life(g):
    """Independent cell-by-cell Conway rule, used as a reference."""
    h, w = g.shape
    new = np.zeros_like(g)
    for r in range(h):
        for c in range(w):
            k = g[max(r - 1, 0):r + 2, max(c - 1, 0):c + 2].sum() - g[r, c]
            new[r, c] = k == 3 or (g[r, c] and k == 2)
    return new


def verify():
    rng = np.random.default_rng(0)
    shapes = {"Square 3x3": SQUARE, "Cross 3x3": CROSS,
              "Asymmetric L": np.array([[0, 0, 0], [0, 1, 1], [0, 1, 0]], bool),
              "Square 5x5": np.ones((5, 5), bool)}
    results = {}
    for name, se in shapes.items():
        ok = True
        for _ in range(100):
            a = rng.random((rng.integers(1, 30), rng.integers(1, 30))) < rng.random()
            e = ndimage.binary_erosion(a, se, border_value=0)
            d = ndimage.binary_dilation(a, se, border_value=0)
            o = ndimage.binary_dilation(e, se, border_value=0)
            mine = opening(a, se)
            ok &= all([np.array_equal(erosion_step(a, se), e), np.array_equal(dilation_step(a, se), d),
                       np.array_equal(mine, o), np.array_equal(opening(mine, se), mine),
                       not (mine & ~a).any()])
        results[name] = bool(ok)
    grids = [rng.random((20, 25)) < rng.random() for _ in range(100)]
    for name, se, k in [("Life notation: square", SQUARE, 8), ("Life notation: cross", CROSS, 4)]:
        results[name] = all(
            np.array_equal(life_step(a, (), (k,), se), erosion_step(a, se)) and
            np.array_equal(life_step(a, range(1, k + 1), range(k + 1), se), dilation_step(a, se))
            for a in grids)
    results["Conway vs cell-by-cell loop"] = all(np.array_equal(life_step(a), loop_life(a)) for a in grids)
    return results


def validate():
    """Compare with well-known Game of Life behaviour."""
    def grid(cells):
        g = np.zeros((12, 12), bool)
        for rc in cells:
            g[rc] = True
        return g
    block = grid([(4, 4), (4, 5), (5, 4), (5, 5)])
    blinker = grid([(5, 4), (5, 5), (5, 6)])
    glider = grid([(1, 2), (2, 3), (3, 1), (3, 2), (3, 3)])
    return {
        "Block stays still": bool(np.array_equal(life_step(block), block)),
        "Blinker has period 2": bool(np.array_equal(simulate(blinker, 2)[2], blinker)
                                     and not np.array_equal(life_step(blinker), blinker)),
        "Glider moves (1,1) in 4 steps": bool(np.array_equal(
            simulate(glider, 4)[4], np.roll(glider, (1, 1), (0, 1)))),
    }


# ===== 6. RESULTS AND VISUALIZATION =====
def save(name, g):
    plt.imsave(OUT / f"{name}.png", np.kron(g, np.ones((10, 10))), cmap="gray", vmin=0, vmax=1)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--image")
    p.add_argument("--no-show", action="store_true")
    args = p.parse_args()
    OUT.mkdir(exist_ok=True)
    img = to_binary(load_input(args.image))
    ops = {"input": img, "erosion": erosion_step(img), "dilation": dilation_step(img),
           "opening": opening(img),
           "reference": ndimage.binary_opening(img, SQUARE)}
    history = simulate(img)
    for name, g in ops.items():
        save(name, g)
    for i in (0, 5, 15, 30):
        save(f"gen{i}", history[i])

    sens = {}
    for name, se in [("square", SQUARE), ("cross", CROSS)]:
        for n in (1, 2, 3):
            a = opening(img, se, n)
            e = ndimage.binary_erosion(img, se, iterations=n)
            b = ndimage.binary_dilation(e, se, iterations=n)
            total, union = a.sum() + b.sum(), (a | b).sum()
            sens[f"{name}{n}"] = {"pixels": int(a.sum()),
                                  "iou": float((a & b).sum() / union) if union else 1.0,
                                  "dice": float(2 * (a & b).sum() / total) if total else 1.0}
    stats = {"pixels": {k: int(v.sum()) for k, v in ops.items()},
             "population": [int(g.sum()) for g in history],
             "density": density_experiment(), "sensitivity": sens,
             "verification": verify(), "validation": validate()}
    (OUT / "stats.json").write_text(json.dumps(stats))
    for key in ("pixels", "sensitivity", "verification", "validation"):
        print(f"\n--- {key} ---")
        for k, v in stats[key].items():
            print(f"{k}: {v}")
    print("\nPopulation (generations 0,5,15,30):", [stats['population'][i] for i in (0, 5, 15, 30)])
    print("Live % at generation 30:", {d: round(v[-1], 1) for d, v in stats["density"].items()})

    fig, ax = plt.subplots(2, 4, figsize=(14, 6))
    shown = [(t, ops[t]) for t in ("input", "erosion", "dilation", "opening")] + \
            [(f"generation {i}", history[i]) for i in (0, 5, 15, 30)]
    for a, (title, g) in zip(ax.flat, shown):
        a.imshow(g, cmap="gray", vmin=0, vmax=1)
        a.set_title(title)
        a.axis("off")
    fig.savefig(OUT / "results.png", dpi=120)
    plt.figure()
    for d, v in stats["density"].items():
        plt.plot(v, label=f"initial density {d}")
    plt.xlabel("Generation")
    plt.ylabel("Live cells (%), mean of 20 runs")
    plt.legend()
    plt.savefig(OUT / "population.png", dpi=120)

    fig3, a3 = plt.subplots()
    view = a3.imshow(history[0], cmap="gray", vmin=0, vmax=1)
    a3.axis("off")

    def draw(i):
        view.set_data(history[i])
        a3.set_title(f"Conway generation {i}, live cells: {history[i].sum()}")

    anim = FuncAnimation(fig3, draw, frames=len(history), interval=300)
    anim.save(OUT / "life.gif", writer=PillowWriter(fps=4))
    if not args.no_show:
        plt.show()


if __name__ == "__main__":
    main()
