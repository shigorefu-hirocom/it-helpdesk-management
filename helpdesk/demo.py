from calendar import monthrange
from datetime import date, timedelta

from .models import CATEGORIES, CLOSED, IN_PROGRESS, NEW, Ticket


EXAMPLES = (
    ("端末が起動しない", "共有端末の電源を入れても画面が表示されません。"),
    ("Wi-Fiに接続できない", "演習室で無線ネットワークに接続できません。"),
    ("パスワードを再設定したい", "演習用アカウントの再設定方法を確認したいです。"),
    ("表計算ソフトが起動しない", "ソフトを開くとエラーが表示されます。"),
    ("プロジェクターの使い方を知りたい", "会議室の画面に端末の映像を表示したいです。"),
)

# 月ごとに件数と状態の分布を変え、毎回同じデータを作る。
MONTHLY_STATUSES = (
    (CLOSED, IN_PROGRESS, CLOSED, NEW, CLOSED, CLOSED, CLOSED, IN_PROGRESS),
    (CLOSED, NEW, CLOSED, CLOSED, IN_PROGRESS, CLOSED, NEW, CLOSED, CLOSED, CLOSED),
    (CLOSED, CLOSED, IN_PROGRESS, CLOSED, NEW, CLOSED, IN_PROGRESS, CLOSED, NEW,
     CLOSED, CLOSED, CLOSED),
    (CLOSED, IN_PROGRESS, NEW, CLOSED, NEW, IN_PROGRESS, NEW, CLOSED, CLOSED, NEW,
     IN_PROGRESS, CLOSED, NEW, CLOSED),
)


def demo_tickets() -> list[Ticket]:
    tickets = []
    for month_index, statuses in enumerate(MONTHLY_STATUSES):
        month = month_index + 8
        for index, status in enumerate(statuses):
            category_index = (index + month_index) % len(CATEGORIES)
            title, description = EXAMPLES[category_index]
            day = monthrange(2026, month)[1] if index == len(statuses) - 1 else index * 2 + 1
            created_at = date(2026, month, day)
            closed_at = None
            if status == CLOSED:
                closed_at = (created_at + timedelta(days=index % 4 + 1)).isoformat()
            tickets.append(Ticket(
                id=len(tickets) + 1,
                title=title,
                description=f"架空の問い合わせです。{description}",
                category=CATEGORIES[category_index],
                status=status,
                created_at=created_at.isoformat(),
                closed_at=closed_at,
            ))
    return tickets
