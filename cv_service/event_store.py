from sqlalchemy.orm import sessionmaker

from database import engine
from models import Event

Session = sessionmaker(bind=engine)


def save_event(
    person_id,
    event_type,
    timestamp,
    dwell_time=None
):
    session = Session()

    event = Event(
        person_id=str(person_id),
        event_type=event_type,
        timestamp=timestamp,
        dwell_time=dwell_time
    )

    session.add(event)
    session.commit()
    session.close()