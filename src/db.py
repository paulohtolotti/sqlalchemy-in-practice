import os

from dotenv import load_dotenv
from sqlalchemy import Engine, MetaData, create_engine
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase, sessionmaker

load_dotenv()
try:
    DB_URL = os.environ["ALL_ACCESS_DB_CONN_STRING"]
except KeyError as e:
    traceback = e.__traceback__
    print(f"Error while fetching database url string: {e.with_traceback(traceback)}")


engine_all_access = create_async_engine(DB_URL, echo=False, echo_pool=True)  # pyright: ignore [reportPossiblyUnboundVariable, reportGeneralTypeIssues]


class Model(DeclarativeBase):
    metadata = MetaData(
        naming_convention={
            "ix": "ix_%(column_0_label)s",
            "uq": "uq_%(table_name)s_%(column_0_name)s",
            "ck": "ck_%(table_name)s_%(constraint_name)s",
            "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
            "pk": "pk_%(table_name)s",  # pk_users
        }
    )


# Classe de sessão para ser usada em outros módulos
Session = async_sessionmaker(engine_all_access, expire_on_commit=False)
