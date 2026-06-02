from fastapi import APIRouter, HTTPException
from app.models.schemas import ServiceRequest, ServiceResponse
from typing import List

router = APIRouter()

# In-memory store (replace with DB later)
services_db: dict = {}
counter = 1


@router.post("/", response_model=ServiceResponse, status_code=201)
def create_service(service: ServiceRequest):
    global counter
    new_service = ServiceResponse(
        id=counter,
        status="active",
        **service.model_dump()
    )
    services_db[counter] = new_service
    counter += 1
    return new_service


@router.get("/", response_model=List[ServiceResponse])
def get_all_services():
    return list(services_db.values())


@router.get("/{service_id}", response_model=ServiceResponse)
def get_service(service_id: int):
    if service_id not in services_db:
        raise HTTPException(status_code=404, detail="Service not found")
    return services_db[service_id]


@router.patch("/{service_id}/status")
def update_service_status(service_id: int, status: str):
    if service_id not in services_db:
        raise HTTPException(status_code=404, detail="Service not found")
    services_db[service_id].status = status
    return {"message": f"Service {service_id} status updated to '{status}'"}