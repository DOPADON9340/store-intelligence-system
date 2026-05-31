from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import sessionmaker
import store_state
from database import engine
from models import Event

app = FastAPI(
    title="Store Intelligence API"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Session = sessionmaker(bind=engine)


@app.get("/")
def home():
    return {
        "status": "running"
    }


@app.get("/events")
def get_events():

    session = Session()

    events = session.query(Event).all()

    result = []

    for event in events:
        result.append(
            {
                "id": event.id,
                "person_id": event.person_id,
                "event_type": event.event_type,
                "timestamp": str(event.timestamp),
                "dwell_time": event.dwell_time
            }
        )

    session.close()

    return result


@app.get("/metrics")
def get_metrics():

    session = Session()

    entries = session.query(Event).filter(
        Event.event_type == "ENTRY"
    ).count()

    exits = session.query(Event).filter(
        Event.event_type == "EXIT"
    ).count()

    occupancy = entries - exits

    session.close()

    return {
        "entries": entries,
        "exits": exits,
        "occupancy": occupancy
    }


@app.get("/occupancy")
def get_occupancy():

    session = Session()

    entries = session.query(Event).filter(
        Event.event_type == "ENTRY"
    ).count()

    exits = session.query(Event).filter(
        Event.event_type == "EXIT"
    ).count()

    occupancy = entries - exits

    session.close()

    return {
        "occupancy": occupancy
    }


@app.get("/avg-dwell-time")
def avg_dwell_time():

    session = Session()

    dwell_events = session.query(Event).filter(
        Event.dwell_time.isnot(None)
    ).all()

    if len(dwell_events) == 0:

        session.close()

        return {
            "avg_dwell_time": 0
        }

    avg_dwell = (
        sum(
            event.dwell_time
            for event in dwell_events
        )
        /
        len(dwell_events)
    )

    session.close()

    return {
        "avg_dwell_time": round(
            avg_dwell,
            2
        )
    }


@app.get("/occupancy-history")
def occupancy_history():

    session = Session()

    events = (
        session.query(Event)
        .order_by(Event.timestamp)
        .all()
    )

    occupancy = 0
    history = []

    for event in events:

        if event.event_type == "ENTRY":
            occupancy += 1

        elif event.event_type == "EXIT":
            occupancy -= 1

        history.append(
            {
                "time": event.timestamp.strftime("%H:%M:%S"),
                "occupancy": occupancy
            }
        )

    session.close()

    return history

@app.get("/queue")
def queue():

    return {
        "queue_count": store_state.queue_count
    }
@app.get("/alerts")
def get_alerts():

    session = Session()

    entries = session.query(Event).filter(
        Event.event_type == "ENTRY"
    ).count()

    exits = session.query(Event).filter(
        Event.event_type == "EXIT"
    ).count()

    occupancy = entries - exits

    dwell_events = session.query(Event).filter(
        Event.dwell_time.isnot(None)
    ).all()

    avg_dwell = 0

    if len(dwell_events) > 0:

        avg_dwell = (
            sum(
                event.dwell_time
                for event in dwell_events
            )
            /
            len(dwell_events)
        )

    session.close()

    alerts = []

    if occupancy > 20:
        alerts.append(
            {
                "type": "CROWD_SURGE",
                "message": f"Occupancy reached {occupancy}"
            }
        )

    if occupancy > 50:
        alerts.append(
            {
                "type": "OVER_CAPACITY",
                "message": f"Occupancy reached {occupancy}"
            }
        )

    if avg_dwell > 300:
        alerts.append(
            {
                "type": "LONG_DWELL",
                "message": "Average dwell time exceeded 5 minutes"
            }
        )

    return alerts


@app.get("/analytics")
def analytics():

    session = Session()

    entries = session.query(Event).filter(
        Event.event_type == "ENTRY"
    ).count()

    exits = session.query(Event).filter(
        Event.event_type == "EXIT"
    ).count()

    occupancy = entries - exits

    dwell_events = session.query(Event).filter(
        Event.dwell_time.isnot(None)
    ).all()

    avg_dwell = 0

    if len(dwell_events) > 0:

        avg_dwell = (
            sum(
                event.dwell_time
                for event in dwell_events
            )
            /
            len(dwell_events)
        )

    session.close()

    return {
        "entries": entries,
        "exits": exits,
        "occupancy": occupancy,
        "avg_dwell_time": round(
            avg_dwell,
            2
        )
    }