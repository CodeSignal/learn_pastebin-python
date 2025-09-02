from fastapi import APIRouter
from fastapi.responses import FileResponse
import os

router = APIRouter()

@router.get("/{full_path:path}")
async def serve_static(full_path: str):
    # Catch-all route to serve index.html for client-side routing
    if full_path.startswith("api/"):
        from fastapi import HTTPException
        raise HTTPException(status_code=404)
    
    if os.path.exists(f"static/{full_path}"):
        return FileResponse(f"static/{full_path}")
    else:
        # Serve index.html for client-side routing
        if os.path.exists("static/index.html"):
            return FileResponse("static/index.html")
        else:
            from fastapi import HTTPException
            raise HTTPException(status_code=404)