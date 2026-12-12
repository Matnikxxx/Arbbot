"""Generic charts and Markdown report assembly for a research run (strategy-neutral).

Every report states that results are hypothetical backtests on historical data, lists the data
coverage and survivorship caveat, and shows gross and net results separately.
"""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

PHASES = ("train", "validation", "test", "forward")
BANNER = ("Historical backtest (hypothetical): simulated trading on past data with modelled costs. "
          "Not live or paper results; past simulated performance does not predict future returns.")


def _series(d: dict) -> pd.Series:
    s = pd.Series(d)
    s.index = pd.to_datetime(s.index)
    return s.sort_index()


def equity_chart(phases: dict, path: Path, title: str):
    fig, axes = plt.subplots(2, 1, figsize=(10, 6), sharex=True, gridspec_kw={"height_ratios": [3, 1.3]})
    for ph, colour in zip(PHASES, ("#4c72b0", "#dd8452", "#55a868", "#8172b3")):
        if ph not in phases:
            continue
        for kind, ls in (("net", "-"), ("gross", ":")):
            s = phases[ph].get(kind, {}).get("equity")
            if s:
                e = _series(s)
                axes[0].plot(e.index, e / e.iloc[0], ls, color=colour, lw=1.2, label=f"{ph} {kind}")
                if kind == "net":
                    dd = _series(phases[ph][kind]["drawdown"])
                    axes[1].fill_between(dd.index, dd.values, 0, color=colour, alpha=0.4)
    axes[0].set_ylabel("growth of 1 (each phase starts at 1)")
    axes[0].legend(fontsize=7, ncol=4)
    axes[0].set_title(title + "\nHistorical backtest (hypothetical)", fontsize=10)
    axes[1].set_ylabel("net drawdown")
    for a in axes:
        a.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(path, dpi=110)
    plt.close(fig)


def cost_chart(cost_rows: dict, path: Path, title: str):
    names = list(cost_rows)
    vals = [cost_rows[n]["sharpe"] for n in names]
    fig, ax = plt.subplots(figsize=(6, 3.2))
    ax.bar(names, vals, color=["#55a868" if v > 0 else "#c44e52" for v in vals])
    ax.axhline(0, color="k", lw=0.8)
    ax.set_ylabel("test-period Sharpe")
    ax.set_title(title + " (historical backtest, hypothetical)", fontsize=9)
    for i, v in enumerate(vals):
        ax.text(i, v, f"{v:.2f}", ha="center", va="bottom" if v >= 0 else "top", fontsize=8)
    fig.tight_layout()
    fig.savefig(path, dpi=110)
    plt.close(fig)


def fmt(x, pct=False, nd=2):
    if x is None or (isinstance(x, float) and x != x):
        return "n/a"
    return f"{x:.{nd}%}" if pct else f"{x:.{nd}f}"


def metrics_table(rows: dict[str, dict]) -> str:
    cols = [("total_return", "Total", True), ("cagr", "CAGR", True), ("volatility", "Vol", True),
            ("sharpe", "Sharpe", False), ("sortino", "Sortino", False), ("calmar", "Calmar", False),
            ("max_drawdown", "Max DD", True), ("trades", "Trades", False), ("win_rate", "Win", True),
            ("profit_factor", "PF", False), ("avg_daily_turnover", "Turnover/day", True)]
    head = "| Phase | " + " | ".join(c[1] for c in cols) + " |\n|---|" + "---|" * len(cols) + "\n"
    body = ""
    for name, m in rows.items():
        cells = []
        for k, _, pct in cols:
            v = m.get(k)
            cells.append(str(v) if k == "trades" else fmt(v, pct))
        body += f"| {name} | " + " | ".join(cells) + " |\n"
    return head + body


def df_table(df: pd.DataFrame) -> str:
    def cell(v):
        return report_cell(v)
    head = "| " + " | ".join(map(str, df.columns)) + " |\n|" + "---|" * len(df.columns) + "\n"
    return head + "".join("| " + " | ".join(cell(v) for v in row) + " |\n" for row in df.itertuples(index=False))


def report_cell(v) -> str:
    if isinstance(v, float):
        return "n/a" if v != v else f"{v:.4g}"
    return str(v)


def write_markdown(path: Path, sections: list[tuple[str, str]], title: str):
    txt = f"# {title}\n\n> {BANNER}\n\n"
    for h, body in sections:
        txt += f"## {h}\n\n{body.strip()}\n\n"
    path.write_text(txt)
