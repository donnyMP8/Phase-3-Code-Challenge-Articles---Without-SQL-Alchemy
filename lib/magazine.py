from .helpers import ensure_str, ensure_type
from .author import Author
from .article import Article
from typing import List, Optional




class Magazine:
    _all = []

    def __init__(self, name: str, category: str):
        ensure_str(name, "Magazine name", min_len=2, max_len=16)
        ensure_str(category, "Magazine category", min_len=1)
        self._name = name
        self._category = category
        Magazine._all.append(self)

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        ensure_str(value, "Magazine name", min_len=2, max_len=16)
        self._name = value

    @property
    def category(self):
        return self._category

    @category.setter
    def category(self, value):
        ensure_str(value, "Magazine category", min_len=1)
        self._category = value

    def articles(self):
        return [a for a in Article._all if a.magazine is self]

    def contributors(self):
        return list({a.author for a in self.articles()})

    def article_titles(self) -> Optional[List[str]]:
        titles = [a.title for a in self.articles()]
        return titles if titles else None

    def contributing_authors(self) -> Optional[List["Author"]]:
        counts = {}
        for a in self.articles():
            counts[a.author] = counts.get(a.author, 0) + 1
        more_than_two = [author for author, c in counts.items() if c > 2]
        return more_than_two or None

    @classmethod
    def top_publisher(cls):
        if not Article._all:
            return None
        return max(cls._all, key=lambda m: len(m.articles()))

    def __repr__(self):
        return f"<Magazine name={self.name!r} category={self.category!r}>"
