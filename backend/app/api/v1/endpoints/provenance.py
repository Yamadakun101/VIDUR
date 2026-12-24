from fastapi import APIRouter, HTTPException
from backend.app.models.provenance import ProvenanceResponse
from backend.app.services.case_service import case_service

router = APIRouter()

@router.get("/cases/{case_id}/provenance/verify", response_model=ProvenanceResponse, summary="VIDUR provenance verification")
async def verify_provenance(case_id: str):
    """Returns cryptographic proof of evidence chain-of-custody, SHA-256 hashes, and provenance status."""
    prov = case_service.get_provenance(case_id)
    if not prov:
        raise HTTPException(status_code=404, detail=f"Provenance records for case '{case_id}' not found")
    return prov
