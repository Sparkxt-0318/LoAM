# Manuscript figures

Regenerate with `python scripts/make_paper_figures.py`. Figure 1 reads
`data/audit/population_audit.csv`; Figure 2 plots three constants from D-057.
Numbers in the captions come from those two sources; nothing here is new
analysis.

## Figure 1. `fig1_break_even_price.png`

**Most credited changes would cost under $2 per credit to detect.** Each point is
one of the 56 registered soil-carbon projects that publish area, credits and
interval (54 ACCU, CAR1459, VCS 4022). The x-axis is the project's break-even
price: the cost of the cheapest sampling campaign that would detect its net
credited SOC change, from VM0042's sample-size equation with the variance table
at its generous corner (D-062), divided by its credited tonnes (log scale).
Colour is the reach category (D-067), defined at CAR1459's disclosed density of
one point per 8 acres and not from price. Rows are LoAM's scope groups and are
never pooled; black ticks are group medians ($0.31 in scope, $0.15 grazing,
$1.74 land use unresolved). Under $2 per credit: 8 of 11 in scope, 33 of 38
grazing, 5 of 7 unresolved. Vertical jitter is for visibility only. Every value
rests on variance measured on research plots about 10,000 times smaller than the
median in-scope project (G9); "outside reach" means denser than any disclosed
campaign, not impossible, and no point is a finding about whether a project's
carbon changed.

## Figure 2. `fig2_registry_deduction.png`

**The same measurement takes a fourfold spread in uncertainty deduction across
registries.** Bars are the effective multiplier k that each protocol applies to a
project's relative standard error to set its uncertainty deduction, read from the
primary texts (D-057): ACCU 0.253, Verra VM0042 v2.2 0.431 (t at 0.667 = 0.4307,
Eq. 74), CAR SEP v1.1 1.028 (1.96 × SE). Labels give the percentile of the
estimated distribution at which credits are issued. For identical soil, design
and variance, CAR's deduction is 4.06 times ACCU's and 2.39 times VM0042's. VCS
4022 applied VM0042 v2.0, which this figure does not represent (D-057).
