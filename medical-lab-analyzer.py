import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)

# ----------------------------------------
# ① CSVなし → Python内でデータ定義
# ----------------------------------------
data = [
    {"patient_id": "A001", "date": "2026-05-01", "test_type": "血糖値", "value": 142, "unit": "mg/dL", "normal_min": 70, "normal_max": 110},
    {"patient_id": "A001", "date": "2026-05-01", "test_type": "CRP",   "value": 0.8,  "unit": "mg/dL", "normal_min": 0,  "normal_max": 0.3},
    {"patient_id": "A002", "date": "2026-05-02", "test_type": "血糖値", "value": 98,  "unit": "mg/dL", "normal_min": 70, "normal_max": 110},
    {"patient_id": "A002", "date": "2026-05-02", "test_type": "CRP",   "value": 0.2,  "unit": "mg/dL", "normal_min": 0,  "normal_max": 0.3},
]

df = pd.DataFrame(data)

# ----------------------------------------
# ② 判定列を追加
# ----------------------------------------
def judge(row):
    if row["value"] < row["normal_min"]:
        return "LOW"
    elif row["value"] > row["normal_max"]:
        return "HIGH"
    else:
        return "NORMAL"

df["judgement"] = df.apply(judge, axis=1)

# ----------------------------------------
# ③ 検査項目別の分布グラフ（KeyError対策済）
# ----------------------------------------
summary = (
    df.groupby(["test_type", "judgement"])
    .size()
    .unstack(fill_value=0)
    .reset_index()
)

# 存在しない列を自動で補完
for col in ["LOW", "NORMAL", "HIGH"]:
    if col not in summary.columns:
        summary[col] = 0

plot_path = OUTPUT_DIR / "test_distribution.png"
summary.set_index("test_type")[["LOW", "NORMAL", "HIGH"]].plot(
    kind="bar", figsize=(10, 6)
)
plt.title("検査結果の分布（検査項目別）")
plt.xlabel("検査項目")
plt.ylabel("件数")
plt.tight_layout()
plt.savefig(plot_path)
plt.close()

# ----------------------------------------
# ④ 患者別レポート生成
# ----------------------------------------
def generate_patient_report(patient_id: str):
    patient_df = df[df["patient_id"] == patient_id]
    report_path = OUTPUT_DIR / f"report_{patient_id}.txt"

    if patient_df.empty:
        report_path.write_text(f"患者 {patient_id} のデータなし", encoding="utf-8")
        return

    lines = []
    lines.append(f"患者ID: {patient_id}")
    lines.append("-" * 40)
    lines.append("検査履歴：")

    for _, row in patient_df.sort_values("date").iterrows():
        line = (
            f"{row['date']} / {row['test_type']} : "
            f"{row['value']}{row['unit']} "
            f"(基準: {row['normal_min']}〜{row['normal_max']}) "
            f"→ 判定: {row['judgement']}"
        )
        lines.append(line)

    abnormal = patient_df[patient_df["judgement"] != "NORMAL"]
    lines.append("")
    if not abnormal.empty:
        lines.append("★ 異常値あり")
    else:
        lines.append("全て基準範囲内です")

    report_path.write_text("\n".join(lines), encoding="utf-8")


# レポート生成
generate_patient_report("A001")
generate_patient_report("A002")

print("KeyError対策版：分析・レポート生成完了")
