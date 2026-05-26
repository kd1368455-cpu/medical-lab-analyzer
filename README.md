# Medical Lab Analyzer

Pythonで作成した **医療検査データ分析ツール** です。  
検査値の正常判定、異常値抽出、可視化、患者別レポート生成など、  
医療システムの基本的な処理を再現したミニ業務アプリケーションです。

本プロジェクトは VSCode を使用して開発しました。

---

## 📌 機能概要

- **検査データの読み込み（コード内で定義）**
- **正常値判定（LOW / NORMAL / HIGH）**
- **異常値の抽出**
- **検査項目別の集計**
- **検査結果の可視化（matplotlib）**
- **患者別レポートの自動生成（txt）**
- **CSV不要でそのまま実行可能**

---

## 📁 フォルダ構成

medical-lab-analyzer/
├── main.py
└── output/
├── test_distribution.png
├── report_A001.txt
└── report_A002.txt

※ `output` フォルダは自動生成されます。

---

## ▶ 実行方法

Python 3.x がインストールされていれば、以下で実行できます。

python main.py

実行後、`output/` フォルダに  
- 検査結果の分布グラフ（PNG）  
- 患者別レポート（TXT）  
が生成されます。

---

## 🧪 使用技術

- Python 3.x
- pandas
- matplotlib
- pathlib

---

## 📝 工夫した点

- **CSVを使わずコード内でデータ定義**  
  → 提出先でファイル欠損エラーが起きないように配慮。

- **医療システムの基本ロジックを再現**  
  - 正常値判定  
  - 異常値抽出  
  - 検査項目別集計  
  - レポート生成  

- **業務システムを意識した構成**  
  → 「入力 → 処理 → 可視化 → 出力」の流れを明確化。

- **例外が出ないように列補完処理を実装**  
  → LOW/NORMAL/HIGH が0件でも安全に動作。

---

## 📌 今後の改善案

- GUI化（Tkinter / PyQt）
- データを外部ファイル（CSV/DB）から読み込む機能
- Webアプリ化（Flask）
- 検査項目の追加・編集機能

---

## 📄 ライセンス

This project is released under the MIT License.
