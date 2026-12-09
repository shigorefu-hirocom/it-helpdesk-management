import sqlite3
from contextlib import closing
from pathlib import Path

from .models import Ticket


class TicketRepository:
    def __init__(self, path: Path):
        self.path = path

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.path)
        connection.row_factory = sqlite3.Row
        return connection

    def initialize(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with closing(self._connect()) as connection, connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS tickets (
                    id INTEGER PRIMARY KEY,
                    title TEXT NOT NULL,
                    description TEXT NOT NULL,
                    category TEXT NOT NULL,
                    status TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    closed_at TEXT,
                    CHECK (closed_at IS NULL OR closed_at >= created_at)
                )
            """)

    def add(self, title: str, description: str, category: str, status: str,
            created_at: str) -> int:
        with closing(self._connect()) as connection, connection:
            cursor = connection.execute(
                """
                INSERT INTO tickets (title, description, category, status, created_at)
                VALUES (?, ?, ?, ?, ?)
                """,
                (title, description, category, status, created_at),
            )
            return cursor.lastrowid

    def get(self, ticket_id: int) -> Ticket | None:
        with closing(self._connect()) as connection:
            row = connection.execute(
                "SELECT * FROM tickets WHERE id = ?", (ticket_id,)
            ).fetchone()
        return Ticket(**dict(row)) if row else None

    def list_all(self) -> list[Ticket]:
        with closing(self._connect()) as connection:
            rows = connection.execute(
                "SELECT * FROM tickets ORDER BY created_at DESC, id DESC"
            ).fetchall()
        return [Ticket(**dict(row)) for row in rows]

    def update_status(self, ticket: Ticket, status: str, closed_at: str | None) -> bool:
        with closing(self._connect()) as connection, connection:
            cursor = connection.execute(
                """
                UPDATE tickets SET status = ?, closed_at = ?
                WHERE id = ? AND status = ? AND closed_at IS ?
                """,
                (status, closed_at, ticket.id, ticket.status, ticket.closed_at),
            )
            return cursor.rowcount == 1

    def add_demo_if_empty(self, tickets: list[Ticket]) -> bool:
        with closing(self._connect()) as connection, connection:
            # 確認と登録の間に別の接続が書き込まないようにする。
            connection.execute("BEGIN IMMEDIATE")
            if connection.execute("SELECT 1 FROM tickets LIMIT 1").fetchone():
                return False
            connection.executemany(
                """
                INSERT INTO tickets
                    (id, title, description, category, status, created_at, closed_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                [
                    (ticket.id, ticket.title, ticket.description, ticket.category,
                     ticket.status, ticket.created_at, ticket.closed_at)
                    for ticket in tickets
                ],
            )
            return True
