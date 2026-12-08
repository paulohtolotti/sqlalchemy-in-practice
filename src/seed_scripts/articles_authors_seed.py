import csv
import datetime
import sys

import rich
from sqlalchemy import delete, select

from src.db import Session
from src.models import BlogArticle, BlogAuthor, BlogSession, BlogView, Product


def _get_reader():
    with open("data/articles.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        yield from reader
        rich.print(f"Closing reader at {sys._getframe().f_code.co_name}")


def get_blog_author(name: str) -> BlogAuthor | None:
    with Session() as s:
        return s.scalar(select(BlogAuthor).where(BlogAuthor.name == name))


def get_product(name: str) -> Product | None:
    with Session() as s:
        return s.scalar(select(Product).where(Product.name == name))



def clean():
    with Session() as s, s.begin():
        s.execute(delete(BlogArticle))
        s.execute(delete(BlogAuthor))


def seed():
    reader = _get_reader()

    all_products: dict[str, Product | None] = {}
    all_authors: dict[str, BlogAuthor] = {}

    with Session() as s, s.begin():
        for row in reader:
            if not all_authors.get(row["author"]):
                blog_author = BlogAuthor(name=row["author"])
                all_authors[row["author"]] = blog_author

            if not all_products.get(row["product"]):
                product = get_product(row["product"])
                all_products[row["product"]] = product

            blog_article = BlogArticle(
                title=row["title"],
                timestamp=datetime.datetime.strptime(row["timestamp"], "%Y-%m-%d %H:%M:%S"),
                author=all_authors[row["author"]],
                product=all_products[row["product"]],
            )
            print(f"Adicionando {blog_article.title} ao banco com produto {blog_article.product}")
            s.add(blog_article)


if __name__ == "__main__":
    clean()
    seed()
