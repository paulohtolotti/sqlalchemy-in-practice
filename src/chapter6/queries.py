import rich
import sqlalchemy as sa

from src.db import Session
from src.models import BlogArticle, BlogView


def visitas_novembro():
    """
    SELECT COUNT(bv.id) FROM blog_views bv
    WHERE bv.timestamp
    BETWEEN '11-01-2022 00:00:00' AND '12-01-2022 00:00:00';
    """
    with Session() as s:
        visits = sa.func.count(BlogView.id).label(None)
        query = (
            sa.select(visits)
            .where(BlogView.timestamp.between('11-01-2022 00:00:00', '12-01-2022 00:00:00'))
        )
        res = s.execute(query).one()
        rich.print(f"{res[0]} visitas em novembro de 2022")

def artigos_mais_vistos_novembro22():
    with Session() as s:
        query = sa.text("""
        SELECT ba.title, COUNT(bv.id) as "visualizações" FROM blog_articles ba
        INNER JOIN blog_views bv ON ba.id = bv.article_id
        WHERE ba.timestamp BETWEEN '11-01-2022 00:00:00' AND '12-01-2022 00:00:00'
        GROUP BY ba.id
        ORDER BY COUNT(bv.id) DESC;
        """)
        views = sa.func.count(BlogView.id).label(None)
        query_orm = (
            sa.select(BlogArticle.title, views)
            .join(BlogArticle.views)
            .where(BlogArticle.timestamp.between('11-01-2022 00:00:00', '12-01-2022 00:00:00'))
            .group_by(BlogArticle.id)
            .order_by(views.desc())
        )
        res = s.execute(query).all()
        res_orm = s.execute(query_orm).all()
        for r in res:
            rich.print(f"{r[0]}: {r[1]} visualizações")

        rich.print("="*50, "ORM", "="*50)
        for r in res_orm:
            rich.print(f"{r[0]}: {r[1]} visualizações")

if __name__ == "__main__":
    #visitas_novembro()
    artigos_mais_vistos_novembro22()