from datetime import datetime
from event_store import save_event

save_event(
    person_id="999",
    event_type="TEST",
    timestamp=datetime.now()
)

print("Inserted Successfully")