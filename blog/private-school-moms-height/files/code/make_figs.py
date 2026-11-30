"""Charts for the blog post 'Why Private School Moms in China Look So Tall'.

Figure 1 plots published mean heights of women (sources in the article)
against the partner height Chinese men call ideal.
Figure 2 plots the school-gate model from height_model.py.

Run from this folder:  python3 make_figs.py   (writes the SVGs two levels up)
"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from height_model import GATE, SHOES, p_given_husband

BLUE = "#1772d0"
GREY = "#9a9a9a"
INK = "#222222"
MID = "#666666"

plt.rcParams.update({
    "svg.fonttype": "none",
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.edgecolor": "#888888",
    "xtick.color": "#444444",
    "ytick.color": "#444444",
    "svg.hashsalt": "private-school-moms-height",
})


def title(fig, text):
    fig.suptitle(text, x=0.012, ha="left", fontsize=12.5, fontweight="bold")


def baselines(path):
    rows = [  # label, detail, height of women (cm), highlighted?
        ("All adult women, national", "measured, 2015 report", 155.8, False),
        ("Women aged 18–44, national", "measured, 2015 report", 157.2, False),
        ("Chengdu women aged 40–44", "measured, 2019", 157.5, True),
        ("Sichuan women aged 20–24", "measured, 2014", 158.0, False),
        ("Women aged 20–24, national", "measured, 2014", 159.9, False),
        ("19-year-olds, national", "estimate, 2019", 163.5, False),
        ("The height men call ideal", "survey of 699 people, 2009", 163.9, True),
    ]
    fig, ax = plt.subplots(figsize=(8.7, 4.3))
    ys = list(range(len(rows)))[::-1]
    ax.axvline(157.5, color="#bbbbbb", lw=1, ls=(0, (4, 3)), zorder=1)
    for y, (name, detail, v, hot) in zip(ys, rows):
        c = BLUE if hot else GREY
        ax.plot([157.5, v], [y, y], color="#dddddd", lw=2, solid_capstyle="round", zorder=1)
        ax.scatter([v], [y], s=70, color=c, zorder=3, edgecolor="white", linewidth=1.5)
        left = v < 157.5  # keep labels clear of the reference line
        ax.text(v - 0.25 if left else v + 0.25, y, f"{v:.1f}",
                ha="right" if left else "left", va="center", fontsize=10.5,
                color=INK, fontweight="bold" if hot else "normal")
    ax.set_yticks(ys)
    ax.set_yticklabels([f"{n}\n{d}" for n, d, _, _ in rows], fontsize=9.5)
    for lab, (_, _, _, hot) in zip(ax.get_yticklabels(), rows):
        lab.set_color(INK if hot else MID)
    ax.set_xlim(154.6, 165.2)
    ax.set_ylim(-0.7, len(rows) - 0.3)
    ax.set_xlabel("Height of women, cm", color="#444444")
    ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False)
    title(fig, "The woman Chinese men call ideal is 6 cm taller than the average\n"
               "Chengdu woman in her early forties")
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    fig.savefig(path)
    plt.close(fig)


def gate(path):
    h = np.linspace(156, 178, 221)
    shoes = 100 * p_given_husband(h, **GATE, shoes=SHOES)
    bare = 100 * p_given_husband(h, **GATE, shoes=0.0)
    fig, ax = plt.subplots(figsize=(8.7, 4.4))
    ax.plot(h, bare, color=GREY, lw=2)
    ax.plot(h, shoes, color=BLUE, lw=2.4)
    for x in (162, 168):
        y = 100 * p_given_husband(x, **GATE, shoes=SHOES)
        ax.scatter([x], [y], s=60, color=BLUE, zorder=4, edgecolor="white", linewidth=1.5)
        ax.annotate(f"{x} cm father: {y:.0f}%", (x, y), xytext=(8, 8),
                    textcoords="offset points", fontsize=10.5, color=INK, fontweight="bold")
    ax.plot([167.6, 168.6], [58.0, 58.0], color=BLUE, lw=2.4)
    ax.text(168.9, 58, "In shoes (hers add 2 cm more than his)", color=INK, fontsize=10.5,
            va="center")
    ax.plot([167.6, 168.6], [51.5, 51.5], color=GREY, lw=2)
    ax.text(168.9, 51.5, "Barefoot", color=MID, fontsize=10.5, va="center")
    ax.set_xlim(156, 178)
    ax.set_xticks([156, 160, 164, 168, 172, 176])
    ax.set_ylim(0, 66)
    ax.set_yticks([0, 10, 20, 30, 40, 50, 60])
    ax.set_yticklabels([f"{t}%" for t in (0, 10, 20, 30, 40, 50, 60)])
    ax.set_xlabel("Father's height, cm", color="#444444")
    ax.set_ylabel("Chance his wife looks as tall or taller", color="#444444")
    ax.grid(axis="y", color="#eeeeee", lw=1)
    ax.set_axisbelow(True)
    title(fig, "Chance alone gives one 162 cm father in four a wife who looks\n"
               "as tall as he does")
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    fig.savefig(path)
    plt.close(fig)


if __name__ == "__main__":
    baselines("../../fig-baselines.svg")
    gate("../../fig-gate.svg")
