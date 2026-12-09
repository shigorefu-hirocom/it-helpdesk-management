from dataclasses import dataclass


NEW = "未対応"
IN_PROGRESS = "対応中"
CLOSED = "対応完了"
STATUSES = (NEW, IN_PROGRESS, CLOSED)
CATEGORIES = ("端末", "ネットワーク", "アカウント", "ソフトウェア", "その他")
TITLE_LIMIT = 80
DESCRIPTION_LIMIT = 2000


@dataclass(frozen=True)
class Ticket:
    id: int
    title: str
    description: str
    category: str
    status: str
    created_at: str
    closed_at: str | None
