"""LibraryInventory: manages Book objects and JSON persistence."""
import json
import logging
from pathlib import Path
from typing import List, Optional

from .book import Book

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
if not logger.handlers:
    ch = logging.StreamHandler()
    ch.setLevel(logging.INFO)
    formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
    ch.setFormatter(formatter)
    logger.addHandler(ch)


class LibraryInventory:
    def __init__(self, file_path: Optional[Path] = None):
        # default to project's catalog.json (two levels up if inside package)
        if file_path is None:
            # If run from cli/main.py, this resolves to project root catalog.json
            file_path = Path(__file__).resolve().parents[1] / "catalog.json"
        self.file_path: Path = Path(file_path)
        self.books: List[Book] = []
        self.load_books()

    def load_books(self) -> None:
        """Load books from JSON file. If missing or corrupted, start empty."""
        try:
            if not self.file_path.exists():
                logger.info(f"No catalog file found at {self.file_path}. Starting with empty catalog.")
                self.books = []
                return
            raw = self.file_path.read_text(encoding="utf-8")
            data = json.loads(raw) if raw.strip() else []
            self.books = [Book(**item) for item in data]
            logger.info(f"Loaded {len(self.books)} books from {self.file_path}.")
        except Exception as exc:
            logger.error(f"Failed to load catalog: {exc}")
            self.books = []

    def save_books(self) -> None:
        """Write current catalog to JSON file (pretty-printed)."""
        try:
            self.file_path.parent.mkdir(parents=True, exist_ok=True)
            data = [b.to_dict() for b in self.books]
            self.file_path.write_text(json.dumps(data, indent=4, ensure_ascii=False), encoding="utf-8")
            logger.info(f"Saved {len(self.books)} books to {self.file_path}.")
        except Exception as exc:
            logger.error(f"Failed to save catalog: {exc}")

    # CRUD / helpers
    def add_book(self, book: Book) -> None:
        """Add a book if ISBN not already present."""
        if self.search_by_isbn(book.isbn):
            logger.error("Book with same ISBN already exists. Skipping add.")
            raise ValueError("Book with this ISBN already exists.")
        self.books.append(book)
        self.save_books()

    def search_by_title(self, title: str) -> List[Book]:
        return [b for b in self.books if title.lower() in b.title.lower()]

    def search_by_isbn(self, isbn: str) -> Optional[Book]:
        return next((b for b in self.books if b.isbn == isbn), None)

    def display_all(self) -> List[Book]:
        return list(self.books)

    def issue_by_isbn(self, isbn: str) -> bool:
        book = self.search_by_isbn(isbn)
        if not book:
            return False
        result = book.issue()
        if result:
            self.save_books()
        return result

    def return_by_isbn(self, isbn: str) -> bool:
        book = self.search_by_isbn(isbn)
        if not book:
            return False
        result = book.return_book()
        if result:
            self.save_books()
        return result
