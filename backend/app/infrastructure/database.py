from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


def database(url: str):
    options = {"pool_pre_ping": True}
    if url.startswith("sqlite"):
        options["connect_args"] = {"check_same_thread": False}
    engine = create_engine(url, **options)
    return engine, sessionmaker(bind=engine, expire_on_commit=False)
