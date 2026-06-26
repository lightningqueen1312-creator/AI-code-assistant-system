from sqlalchemy import *

engine = create_engine("sqlite:///history.db")

metadata = MetaData()

history = Table(
    "history",
    metadata,

    Column("id", Integer, primary_key=True),
    Column("question", String),
    Column("answer", String)
)

metadata.create_all(engine)