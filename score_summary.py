import base64
import io
import sys

import matplotlib
import matplotlib.pyplot as plt
import pandas as pd

matplotlib.use("Agg")
plt.rcParams["font.family"] = "Yu Gothic"

sys.stdout.reconfigure(encoding="utf-8")

CSV_FILE = "課題2.csv"
HTML_FILE = "score_summary.html"


def build_summary(df: pd.DataFrame) -> pd.DataFrame:
    grouped = df.groupby("名前")["スコア"]
    summary = grouped.agg(平均点="mean", 最高点="max", 最低点="min").round(1)

    max_rows = df.loc[grouped.idxmax()].set_index("名前")["科目"]
    min_rows = df.loc[grouped.idxmin()].set_index("名前")["科目"]
    summary["最高点科目"] = max_rows
    summary["最低点科目"] = min_rows

    order = df["名前"].drop_duplicates()
    summary = summary.loc[order, ["平均点", "最高点", "最高点科目", "最低点", "最低点科目"]]
    return summary.reset_index()


def build_chart_base64(summary: pd.DataFrame) -> str:
    chart_data = summary.set_index("名前")[["平均点", "最高点", "最低点"]]
    ax = chart_data.plot(kind="bar", figsize=(8, 5), rot=0)
    ax.set_ylabel("スコア")
    ax.set_title("参加者別スコア集計")
    ax.legend(title="", loc="upper center", bbox_to_anchor=(0.5, 1.18), ncol=3, frameon=False)
    ax.set_ylim(0, chart_data.to_numpy().max() * 1.15)
    for container in ax.containers:
        ax.bar_label(container, fmt="%.1f", padding=2)
    plt.tight_layout()

    buf = io.BytesIO()
    plt.savefig(buf, format="png", dpi=120)
    plt.close()
    buf.seek(0)
    return base64.b64encode(buf.read()).decode("ascii")


def build_html(summary: pd.DataFrame, chart_b64: str) -> str:
    table_html = summary.to_html(border=0, classes="score-table", index=False)
    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<title>参加者別スコア集計</title>
<style>
  body {{ font-family: "Yu Gothic", sans-serif; margin: 2rem; }}
  h1 {{ font-size: 1.4rem; }}
  .score-table {{ border-collapse: collapse; margin-top: 1rem; }}
  .score-table th, .score-table td {{
    border: 1px solid #ccc; padding: 0.5rem 1rem; text-align: right;
  }}
  .score-table th {{ background: #f2f2f2; }}
  img {{ margin-top: 2rem; max-width: 100%; }}
</style>
</head>
<body>
  <h1>参加者別スコア集計（平均点・最高点・最低点）</h1>
  {table_html}
  <img src="data:image/png;base64,{chart_b64}" alt="スコア集計グラフ">
</body>
</html>
"""


def main():
    df = pd.read_csv(CSV_FILE)
    summary = build_summary(df)
    chart_b64 = build_chart_base64(summary)
    html = build_html(summary, chart_b64)

    with open(HTML_FILE, "w", encoding="utf-8") as f:
        f.write(html)

    print(summary.to_string())
    print(f"\nHTMLファイルを出力しました: {HTML_FILE}")


if __name__ == "__main__":
    main()
