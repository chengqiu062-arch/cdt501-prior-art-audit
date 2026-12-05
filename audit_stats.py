import csv
import math
import os

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    HAVE_MPL = True
except ImportError:
    HAVE_MPL = False

ITEMS = ["P1_stated", "P2_measured", "P3_any_metric",
         "R1_artefact", "R2_tolerance", "R3_code_released"]
LABELS = ["P1  preservation stated", "P2  preservation measured vs tolerance",
          "P3  any numeric fidelity metric", "R1  per-pixel change artefact",
          "R2  tolerance for acceptable change", "R3  code or weights released"]

HERE = os.path.dirname(os.path.abspath(__file__))
SHEET = os.path.join(HERE, "coding_sheet.csv")


def wilson(k, n, z=1.96):
    if n == 0:
        return (0.0, 0.0, 0.0)
    p = k / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return (p, max(0.0, centre - half), min(1.0, centre + half))


def load(path):
    if not os.path.exists(path):
        raise FileNotFoundError(
            "找不到 %s。请把 coding_sheet.csv 和本脚本放在同一个文件夹。" % path)
    with open(path, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    for r in rows:
        for it in ITEMS:
            v = r[it].strip().upper()
            if v not in {"0", "1", "NA"}:
                raise ValueError("bad code %s=%r in %s" % (it, v, r["source_id"]))
            r[it] = None if v == "NA" else int(v)
    return rows


rows = load(SHEET)
print("读到 %d 个来源" % len(rows))

out = []
for it, lab in zip(ITEMS, LABELS):
    rec = {"item": it, "label": lab}
    for s in ("patent", "paper"):
        vals = [r[it] for r in rows if r["stratum"] == s and r[it] is not None]
        rec[s + "_k"], rec[s + "_n"] = sum(vals), len(vals)
    vals = [r[it] for r in rows if r[it] is not None]
    p, lo, hi = wilson(sum(vals), len(vals))
    rec.update(all_k=sum(vals), all_n=len(vals), share=p, ci_lo=lo, ci_hi=hi)
    out.append(rec)

for r in out:
    print("%-18s patents %d/%d  papers %d/%d  all %d/%d = %.0f%% [%.0f-%.0f]"
          % (r["item"], r["patent_k"], r["patent_n"], r["paper_k"], r["paper_n"],
             r["all_k"], r["all_n"], 100 * r["share"],
             100 * r["ci_lo"], 100 * r["ci_hi"]))

csv_path = os.path.join(HERE, "results_by_item.csv")
with open(csv_path, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(out[0].keys()))
    w.writeheader()
    w.writerows(out)
print("已写出", csv_path)

if HAVE_MPL:
    order = list(range(len(ITEMS)))[::-1]
    fig, ax = plt.subplots(figsize=(7.0, 3.1), dpi=300)
    shares = [100 * out[i]["share"] for i in order]
    ax.barh([LABELS[i] for i in order], shares, color="#1F4E79", height=0.55)
    for y, i in enumerate(order):
        r = out[i]
        ax.text(100 * r["share"] + 1.5, y,
                "%d/%d  (%.0f%%)" % (r["all_k"], r["all_n"], 100 * r["share"]),
                va="center", fontsize=8.5, color="#333333")
    ax.set_xlim(0, 100)
    ax.set_xlabel("Share of applicable sources coded 1 (%)", fontsize=9)
    ax.tick_params(axis="y", labelsize=8.5)
    ax.tick_params(axis="x", labelsize=8)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.grid(axis="x", color="#DDDDDD", linewidth=0.6)
    ax.set_axisbelow(True)
    fig.tight_layout()

    png = os.path.join(HERE, "figure1_reporting_rates.png")
    fig.savefig(png)
    plt.close(fig)
    print("已写出", png)
else:
    print("未安装 matplotlib，已跳过图 1")
#（注：内容由AI生成）
