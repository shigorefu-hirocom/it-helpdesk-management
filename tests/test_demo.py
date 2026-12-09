from collections import Counter

from helpdesk.demo import demo_tickets
from helpdesk.models import CATEGORIES, CLOSED, IN_PROGRESS, NEW
from helpdesk.repository import TicketRepository
from helpdesk.service import HelpdeskService


def test_demo_is_reproducible_and_keeps_existing_data(tmp_path):
    expected = demo_tickets()
    assert demo_tickets() == expected
    assert Counter(ticket.created_at[:7] for ticket in expected) == {
        "2026-08": 8, "2026-09": 10, "2026-10": 12, "2026-11": 14,
    }
    assert {ticket.category for ticket in expected} == set(CATEGORIES)
    assert all((ticket.closed_at is not None) == (ticket.status == CLOSED) for ticket in expected)

    repository = TicketRepository(tmp_path / "demo.sqlite3")
    repository.initialize()
    assert repository.add_demo_if_empty(expected)
    service = HelpdeskService(repository)
    tickets = service.list_tickets()
    assert tickets == expected[::-1]
    assert service.status_counts(tickets) == {NEW: 10, IN_PROGRESS: 8, CLOSED: 26}

    ticket_id = service.create_ticket("授業で追加", "動作確認", "その他")
    repository.initialize()
    assert not repository.add_demo_if_empty(expected)
    assert len(service.list_tickets()) == 45
    assert service.get_ticket(ticket_id).title == "授業で追加"


def test_demo_does_not_mix_with_existing_tickets(tmp_path):
    repository = TicketRepository(tmp_path / "other.sqlite3")
    repository.initialize()
    service = HelpdeskService(repository)
    ticket_id = service.create_ticket("先に登録したデータ", "動作確認", "端末")

    assert not repository.add_demo_if_empty(demo_tickets())
    assert [ticket.id for ticket in service.list_tickets()] == [ticket_id]
