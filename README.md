# ITサポート管理システム

## システムの概要

ある会社では、社員から「社内Wi-Fiに接続できない」「業務用PCが起動しない」といった問い合わせが、メールや口頭でITサポート窓口に寄せられます。対応状況を共有しやすくし、担当者が交代しても対応を引き継げるよう、社内の問い合わせをこのシステムで一元管理しています。

受付では件名・カテゴリー・内容を入力し、発行された受付番号で問い合わせを識別します。ITサポート担当者は一覧から詳細を確認し、対応の進み具合を「未対応」「対応中」「対応完了」で管理します。登録日と完了日を確認でき、画面上部には状態別の件数が表示されます。

このシステムはPython、Tkinter、SQLiteで動作します。

## 自主課題

管理者向けWord報告、UIの変更、自動テスト、担当者の引き継ぎを扱う4つのSkillを作ります。[課題と提出方法](TASK.md)を確認してください。

## 準備

Python 3.11以上と、Tkinterでウィンドウを開ける環境が必要です。リポジトリのルートで実行してください。Windowsで `python` が見つからない場合は `py -3`、Linuxでは `python3` を使ってください。

```text
python --version
python -m tkinter
```

Tkinterの確認ウィンドウが出たら閉じてください。開けない場合は、Tkを含むPythonを利用してください。アプリ本体に追加のPythonパッケージは不要です。

## 起動

担当者用画面で、一覧と詳細の確認、状態の変更、新規登録ができます。デモでは2026年8〜11月に登録された架空の問い合わせ44件が表示されます。

```text
python -m helpdesk --demo
```

受付用画面を試すには、同じフォルダーで別のターミナルを開きます。画面で登録し、担当者用画面で「一覧を更新」を押してください。両方で同じデータが見えます。

```text
python -m helpdesk --mode intake --demo
```

- `--demo` を付けた場合は `data/helpdesk-demo.sqlite3`、付けない場合は空の状態から始まる `data/helpdesk.sqlite3` を使用します。
- `--db パス` で保存先を指定できます。複数の画面で同じファイルを使う場合は、両方に同じパスを指定します。
- デモデータを追加するのは、指定したデータベースの問い合わせが0件のときです。新しいパスを指定すれば、元の44件を再現できます。
- ウィンドウを開かずに分析用のデータベースだけ作るには、次のコマンドを使います。

```text
python -m helpdesk --demo --init-only --db data/analysis.sqlite3
```

## テスト

仮想環境を作り、テスト用パッケージを導入します。

```text
python -m venv .venv
```

Linuxでは `source .venv/bin/activate`、Windows PowerShellでは `.venv\Scripts\Activate.ps1` です。

```text
python -m pip install -r requirements-dev.txt
python -m pytest
```

テストは一時ディレクトリ内のSQLiteを使います。アプリの確認は受付用と担当者用の両方で行ってください。

## 資料

- [アーキテクチャ](docs/architecture.md)
- [データベース](docs/database.md)
- [UIスタイルガイド](docs/ui-style-guide.md)
- [業務ルール](docs/business-rules.md)
