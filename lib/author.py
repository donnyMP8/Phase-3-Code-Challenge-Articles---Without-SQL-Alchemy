from .helpers import ensure_str, ensure_type
from .article import Article
from .magazine import Magazine
from typing import List, Optional



class Author:
    def __init__(self, name: str):
        ensure_str(name, "Author name", min_len=1)
        self._name = name

    @property
    def name(self):
        return self._name

    def articles(self) -> List["Article"]:
        return [a for a in Article._all if a.author is self]

    def magazines(self) -> List["Magazine"]:
        mags = []
        for a in self.articles():
            if a.magazine not in mags:
                mags.append(a.magazine)
        return mags

    def add_article(self, magazine: "Magazine", title: str) -> "Article":
        ensure_type(magazine, Magazine, "magazine")
        return Article(self, magazine, title)

    def topic_areas(self) -> Optional[List[str]]:
        mags = self.magazines()
        if not mags:
            return None
        return list({m.category for m in mags})

    def __repr__(self):
        return f"<Author name={self.name!r}>"
