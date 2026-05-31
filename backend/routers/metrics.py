
from fastapi import APIRouter
router=APIRouter()

@router.get('/metrics')
def metrics():
    return {'occupancy':0,'entries':0,'avg_dwell_time':0}
