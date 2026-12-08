"""Draw the two manuscript figures in docs/paper/figures/.

Figure 1: break-even price per project, by scope group and reach category,
from data/audit/population_audit.csv (WP2 output; regenerate that file with
scripts/run_population_audit.py first if the audit changes).

Figure 2: the effective uncertainty-deduction multiplier k of each registry
(D-057). These three constants are read from the protocols' primary texts and
are typed here, not computed.

Usage:  python scripts/make_paper_figures.py
Needs:  matplotlib, numpy, pandas (the [derive] extra or any plotting env).
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.ticker import FixedFormatter, FixedLocator, NullLocator

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "data" / "audit" / "population_audit.csv"
OUT = ROOT / "docs" / "paper" / "figures"

plt.rcParams.update({
    "font.size": 9, "axes.titlesize": 9, "axes.labelsize": 9,
    "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 8,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlelocation": "left", "legend.frameon": False,
    "xtick.direction": "out", "ytick.direction": "out",
    "savefig.dpi": 400, "savefig.bbox": "tight",
})

CAT_COL = {"inside_reach": "#2b6ca3", "within_uncertainty_band": "#9a9a9a",
           "outside_reach": "#d9822b"}
CAT_LAB = {"inside_reach": "Inside reach", "within_uncertainty_band": "Within uncertainty band",
           "outside_reach": "Outside reach"}
GROUPS = [("in_scope", "Cropland, in scope"),
          ("out_of_scope:grazing_pasture", "Grazing / pasture"),
          ("out_of_scope:land_use_unresolved", "Land use unresolved")]


def figure1(df: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(7.2, 2.7))
    rng = np.random.default_rng(7)
    df = df.copy()
    df["yj"] = np.nan
    ylabels = []
    for i, (g, name) in enumerate(GROUPS):
        y = len(GROUPS) - 1 - i
        idx = df.index[df.group == g]
        df.loc[idx, "yj"] = y + rng.uniform(-0.18, 0.18, len(idx))
        ylabels.append((y, f"{name}\n(n = {len(idx)})"))
    for cat, col in CAT_COL.items():
        s = df[df.reach_category == cat]
        ax.scatter(s.break_even_price_usd_per_tco2e, s.yj, s=22, color=col, alpha=0.85,
                   edgecolor="white", linewidth=0.4, zorder=3)
    for i, (g, _) in enumerate(GROUPS):
        y = len(GROUPS) - 1 - i
        med = df.loc[df.group == g, "break_even_price_usd_per_tco2e"].median()
        ax.plot([med, med], [y - 0.3, y + 0.3], color="black", lw=1.6, zorder=2)
    yin = len(GROUPS) - 1
    for pid in ["VCS 4022", "CAR1459"]:
        r = df[df.project_id == pid].iloc[0]
        ax.annotate(pid, xy=(r.break_even_price_usd_per_tco2e, r.yj),
                    xytext=(r.break_even_price_usd_per_tco2e, yin + 0.45),
                    ha="center", va="bottom", fontsize=8,
                    arrowprops=dict(arrowstyle="-", lw=0.5, color="0.4", shrinkA=0, shrinkB=2))
    ax.set_xscale("log")
    ax.xaxis.set_major_locator(FixedLocator([0.01, 0.1, 1, 10, 100]))
    ax.xaxis.set_major_formatter(FixedFormatter(["$0.01", "$0.1", "$1", "$10", "$100"]))
    ax.xaxis.set_minor_locator(NullLocator())
    ax.set_xlim(0.0015, 400)
    ax.set_yticks([y for y, _ in ylabels])
    ax.set_yticklabels([lab for _, lab in ylabels])
    ax.set_ylim(-0.6, len(GROUPS) - 0.2)
    ax.set_xlabel("Break-even price: sampling cost to detect the credited change, "
                  "per credit (USD/tCO₂e)")
    ax.set_title("Most credited changes would cost under $2 per credit to detect")
    handles = [Line2D([], [], marker="o", ls="", color=CAT_COL[c], label=CAT_LAB[c], markersize=5)
               for c in CAT_COL] + [Line2D([], [], color="black", lw=1.6, label="Group median")]
    ax.legend(handles=handles, loc="lower right", fontsize=7, handletextpad=0.3, borderaxespad=0.2)
    ax.text(0.99, 0.97, "← lower = cheaper to verify", transform=ax.transAxes,
            ha="right", va="top", fontsize=8, color="0.5")
    fig.savefig(OUT / "fig1_break_even_price.png")
    plt.close(fig)


def figure2() -> None:
    reg = pd.DataFrame({"name": ["ACCU", "VM0042 v2.2", "CAR SEP v1.1"],
                        "k": [0.253, 0.431, 1.028],          # D-057
                        "pct": ["40th", "33.3rd", "15.2nd"]})  # D-057
    fig, ax = plt.subplots(figsize=(3.15, 1.8))
    ypos = np.arange(3)[::-1]
    ax.barh(ypos, reg.k, color=["#7fa7c9", "#7fa7c9", "#2b6ca3"], height=0.6)
    for y, k, p in zip(ypos, reg.k, reg.pct):
        ax.text(k + 0.03, y, f"{k:.3f} ({p} pct.)", va="center", fontsize=7)
    ax.set_yticks(ypos)
    ax.set_yticklabels(reg.name)
    ax.set_xlim(0, 1.6)
    ax.set_xticks([0, 0.5, 1.0])
    ax.set_xlabel("Deduction per unit relative SE")
    ax.set_title("Fourfold spread in deduction")
    fig.savefig(OUT / "fig2_registry_deduction.png")
    plt.close(fig)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    figure1(pd.read_csv(AUDIT))
    figure2()
    print(f"wrote {OUT / 'fig1_break_even_price.png'} and {OUT / 'fig2_registry_deduction.png'}")
