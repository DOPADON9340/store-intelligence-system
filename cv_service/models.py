from sqlalchemy.orm import declarative_base
from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import DateTime
from sqlalchemy import Float

Base = declarative_base()


class Event(Base):

    __tablename__ = "events"

    id = Column(
        Integer,
        primary_key=True
    )

    person_id = Column(String)

    event_type = Column(String)

    timestamp = Column(DateTime)

    dwell_time = Column(
        Float,
        nullable=True
    )