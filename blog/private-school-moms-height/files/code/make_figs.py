"""Charts for the blog post 'Why Private School Moms in China Look So Tall'.

Figure 1 plots published mean heights of Chinese women (sources in the article).
Figure 2 plots the school-gate model from height_model.py.

Run from this folder:  python3 make_figs.py   (writes the SVGs two levels up)
"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from height_model import R, p_given_husband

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
    rows = [  # label, detail, mean height of women (cm), urban sample?
        ("All women aged 18–44", "national, measured, 2015–19", 158.0, False),
        ("Wives in the CFPS panel", "national household survey", 159.9, False),
        ("Shanghai women aged 30–44", "measured, 2020", 160.0, True),
        ("Urban workers, 12 cities", "survey, 2005", 160.4, True),
        ("All women aged 20–24", "national, measured, 2020", 160.6, False),
        ("Beijing dating-site users", "profiles, 2013", 161.5, True),
        ("Job seekers, 287 cities", "resumes, 2014", 162.0, True),
        ("All 19-year-olds", "national estimate, 2019", 163.5, False),
    ]
    fig, ax = plt.subplots(figsize=(8.7, 4.6))
    ys = list(range(len(rows)))[::-1]
    ax.axvline(158.0, color="#bbbbbb", lw=1, ls=(0, (4, 3)), zorder=1)
    for y, (name, detail, v, city) in zip(ys, rows):
        c = BLUE if city else GREY
        ax.plot([158.0, v], [y, y], color="#dddddd", lw=2, solid_capstyle="round", zorder=1)
        ax.scatter([v], [y], s=70, color=c, zorder=3, edgecolor="white", linewidth=1.5)
        ax.text(v + 0.22, y, f"{v:.1f}", ha="left", va="center", fontsize=10.5,
                color=INK, fontweight="bold" if city else "normal")
    ax.set_yticks(ys)
    ax.set_yticklabels([f"{n}\n{d}" for n, d, _, _ in rows], fontsize=9.5)
    for lab, (_, _, _, city) in zip(ax.get_yticklabels(), rows):
        lab.set_color(INK if city else MID)
    ax.set_xlim(157.2, 164.6)
    ax.set_ylim(-0.7, len(rows) - 0.3)
    ax.set_xlabel("Mean height of women, cm", color="#444444")
    ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False)
    ax.scatter([], [], s=70, color=BLUE, label="Urban sample")
    ax.scatter([], [], s=70, color=GREY, label="National sample")
    ax.legend(loc="upper right", frameon=False, fontsize=10, handletextpad=0.3,
              bbox_to_anchor=(1.0, 0.99))
    title(fig, "Urban samples of Chinese women sit 2 to 4 cm above the national 158.0 cm")
    fig.tight_layout(rect=(0, 0, 1, 0.97))
    fig.savefig(path)
    plt.close(fig)


def gate(path):
    mu_h, mu_w, sd_h, sd_w = 173.0, 162.0, 6.0, 5.0
    h = np.linspace(162, 182, 201)
    shoes = 100 * p_given_husband(h, mu_h, mu_w, sd_h, sd_w, R, 2.0)
    bare = 100 * p_given_husband(h, mu_h, mu_w, sd_h, sd_w, R, 0.0)
    fig, ax = plt.subplots(figsize=(8.7, 4.4))
    ax.plot(h, bare, color=GREY, lw=2)
    ax.plot(h, shoes, color=BLUE, lw=2.4)
    for x in (166, 173):
        y = 100 * p_given_husband(x, mu_h, mu_w, sd_h, sd_w, R, 2.0)
        ax.scatter([x], [y], s=60, color=BLUE, zorder=4, edgecolor="white", linewidth=1.5)
        ax.annotate(f"{x} cm father: {y:.0f}%", (x, y), xytext=(8, 8),
                    textcoords="offset points", fontsize=10.5, color=INK, fontweight="bold")
    ax.plot([172.2, 173.2], [45.0, 45.0], color=BLUE, lw=2.4)
    ax.text(173.5, 45, "In shoes (hers add 2 cm more than his)", color=INK, fontsize=10.5,
            va="center")
    ax.plot([172.2, 173.2], [39.5, 39.5], color=GREY, lw=2)
    ax.text(173.5, 39.5, "Barefoot", color=MID, fontsize=10.5, va="center")
    ax.set_xlim(162, 182)
    ax.set_xticks([162, 166, 170, 174, 178, 182])
    ax.set_ylim(0, 52)
    ax.set_yticks([0, 10, 20, 30, 40, 50])
    ax.set_yticklabels([f"{t}%" for t in (0, 10, 20, 30, 40, 50)])
    ax.set_xlabel("Father's height, cm", color="#444444")
    ax.set_ylabel("Chance his wife looks as tall or taller", color="#444444")
    ax.grid(axis="y", color="#eeeeee", lw=1)
    ax.set_axisbelow(True)
    title(fig, "With no preference for tall wives, one 166 cm father in four has a wife\n"
               "who looks as tall as he does")
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    fig.savefig(path)
    plt.close(fig)


if __name__ == "__main__":
    baselines("../../fig-baselines.svg")
    gate("../../fig-gate.svg")
