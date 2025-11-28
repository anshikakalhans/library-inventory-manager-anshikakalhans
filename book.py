"""Book model for Library Inventory Manager"""
from dataclasses import dataclass

@dataclass
class Book:
    title: str
    author: str
    isbn: str
    status: str = "available"

    def __str__(self):
        return f"{self.title} — {self.author} | ISBN: {self.isbn} | {self.status}"

    def to_dict(self) -> dict:
        return {
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn,
            "status": self.status,
        }

    def issue(self) -> bool:
        """Mark book as issued if available. Returns True on success."""
        if self.status == "available":
            self.status = "issued"
            return True
        return False

    def return_book(self) -> bool:
        """Mark book as available if it was issued. Returns True on success."""
        if self.status == "issued":
            self.status = "available"
            return True
        return False

    def is_available(self) -> bool:
        return self.status == "available"
