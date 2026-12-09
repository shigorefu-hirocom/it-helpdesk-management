import argparse
import sqlite3
from pathlib import Path

from .demo import demo_tickets
from .repository import TicketRepository
from .service import HelpdeskService


def main() -> None:
    parser = argparse.ArgumentParser(description="ITサポート管理システム")
    parser.add_argument("--mode", choices=("staff", "intake"), default="staff",
                        help="staff: 担当者用 / intake: 受付用")
    parser.add_argument("--demo", action="store_true", help="空のDBにデモデータを追加")
    parser.add_argument("--db", type=Path, help="SQLiteファイルのパス")
    parser.add_argument("--init-only", action="store_true", help="DBを準備して終了")
    args = parser.parse_args()

    filename = "helpdesk-demo.sqlite3" if args.demo else "helpdesk.sqlite3"
    path = args.db or Path("data") / filename
    repository = TicketRepository(path)
    try:
        repository.initialize()
        if args.demo:
            added = repository.add_demo_if_empty(demo_tickets())
            print("デモデータを追加しました。" if added else "既存のデータを使用します。")
    except (OSError, sqlite3.Error) as error:
        parser.exit(1, f"データベースを準備できませんでした。{error}\n")

    if args.init_only:
        print(f"データベース: {path.resolve()}")
        return

    try:
        import tkinter as tk

        from .ui import IntakeWindow, StaffWindow
    except ImportError:
        parser.exit(1, "Tkinterを利用できません。Tk対応のPythonを使用してください。\n")

    try:
        root = tk.Tk()
    except tk.TclError as error:
        parser.exit(1, f"画面を開けませんでした。{error}\n")

    service = HelpdeskService(repository)
    if args.mode == "intake":
        IntakeWindow(root, service)
    else:
        StaffWindow(root, service)
    root.mainloop()


if __name__ == "__main__":
    main()
