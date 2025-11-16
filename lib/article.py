from .helpers import ensure_str, ensure_type
from .author import Author
from .magazine import Magazine
from typing import List, Optional

                            
class Article:
    _all = []

    def __init__(self, author: Author, magazine: Magazine, title: str):
        ensure_type(author, Author, "author")
        ensure_type(magazine, Magazine, "magazine")
        ensure_str(title, "Article title", min_len=5, max_len=50)

        self._author = author
        self._magazine = magazine
        self._title = title

        Article._all.append(self)

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, value):
        ensure_type(value, Author, "author")
        self._author = value

    @property
    def magazine(self):
        return self._magazine

    @magazine.setter
    def magazine(self, value):
        ensure_type(value, Magazine, "magazine")
        self._magazine = value

    @property
    def title(self):
        return self._title

    def __repr__(self):
        return f"<Article title={self.title!r}>"
