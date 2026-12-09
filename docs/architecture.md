# アーキテクチャ

```text
受付用画面 / 担当者用画面 (ui.py)
              ↓
    HelpdeskService (service.py)
              ↓
    TicketRepository (repository.py)
              ↓
            SQLite
```

| 場所 | 役割 |
| --- | --- |
| `helpdesk/__main__.py` | 引数に応じてDBと画面を準備する。初期化のみの指定でも起動できる |
| `helpdesk/ui.py` | `IntakeWindow` は入力フォーム、`StaffWindow` は一覧、詳細、状態編集を担当する |
| `helpdesk/service.py` | 入力検証、状態と完了日の更新、画面上の件数計算を担当する |
| `helpdesk/repository.py` | DBの作成、問い合わせの取得、登録、更新を担当する |
| `helpdesk/models.py` | 1件のレコードを表す `Ticket` と、状態やカテゴリーの定数を定義する |
| `helpdesk/demo.py` | 毎回同じ架空のデモレコードを用意する |
| `tests/` | 一時DBで入力、永続化、状態遷移、デモデータを確認する |

受付と担当者用画面で登録処理を共用します。受付フォームの値は `HelpdeskService.create_ticket()` が検証し、`TicketRepository.add()` が登録します。担当者用画面は `list_tickets()` が返した一覧を使って詳細と全件の状態別件数を表示します。

状態の変更では、一覧を取得した時点の `Ticket` をサービスに渡します。リポジトリは保存時に状態と完了日を照合し、表示中の内容とDBの内容が違えば更新を拒否します。「一覧を更新」で再取得できます。アプリを2つ起動した場合も共有DBの内容は再取得時に反映されます。

アプリ用の更新処理と、授業で作成する分析・レポートの処理は分けます。機能変更時は、両画面から使う規則をサービスに置きます。
