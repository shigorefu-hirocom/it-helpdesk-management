from collections.abc import Callable
from datetime import date, datetime, timedelta, timezone

from .models import (
    CATEGORIES, CLOSED, DESCRIPTION_LIMIT, NEW, STATUSES, TITLE_LIMIT, Ticket,
)
from .repository import TicketRepository


JST = timezone(timedelta(hours=9))


def today_in_japan() -> date:
    return datetime.now(JST).date()


class TicketError(ValueError):
    pass


class HelpdeskService:
    def __init__(self, repository: TicketRepository,
                 today: Callable[[], date] = today_in_japan):
        self.repository = repository
        self.today = today

    def create_ticket(self, title: str, description: str, category: str) -> int:
        title = title.strip()
        description = description.strip()
        if not 1 <= len(title) <= TITLE_LIMIT:
            raise TicketError(f"件名を1〜{TITLE_LIMIT}文字で入力してください。")
        if not 1 <= len(description) <= DESCRIPTION_LIMIT:
            raise TicketError(f"内容を1〜{DESCRIPTION_LIMIT}文字で入力してください。")
        if category not in CATEGORIES:
            raise TicketError("カテゴリーを選択してください。")
        return self.repository.add(
            title, description, category, NEW, self.today().isoformat()
        )

    def get_ticket(self, ticket_id: int) -> Ticket:
        ticket = self.repository.get(ticket_id)
        if ticket is None:
            raise TicketError("指定された問い合わせが見つかりません。")
        return ticket

    def list_tickets(self) -> list[Ticket]:
        return self.repository.list_all()

    def change_status(self, ticket: Ticket, status: str) -> None:
        if status not in STATUSES:
            raise TicketError("状態を選択してください。")
        if ticket.status == status:
            return

        closed_at = None
        if status == CLOSED:
            closed_at = self.today().isoformat()
            if closed_at < ticket.created_at:
                raise TicketError("完了日が登録日より前です。日付を確認してください。")

        if not self.repository.update_status(ticket, status, closed_at):
            raise TicketError("状態が変更されています。一覧を更新してからやり直してください。")

    @staticmethod
    def status_counts(tickets: list[Ticket]) -> dict[str, int]:
        counts = dict.fromkeys(STATUSES, 0)
        for ticket in tickets:
            counts[ticket.status] += 1
        return counts
