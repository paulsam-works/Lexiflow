import os
import tempfile
from typing import Optional

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from starlette.background import BackgroundTask
from utility.LineageModel import LineageFull
from utility.lineageUtil import _build_lineage
from utility.commonUtil import generate_etl_filename

app = FastAPI(
    title="Data Governance Metadata API",
    description="Refactored API utilizing specific direct service calls.",
    version="2.0.0"
)


# ---------------------------------------------------------------------------
# Core Service Functions
# ---------------------------------------------------------------------------

def getLineage(scripts_loc: str, config_exten: str) -> LineageFull:
    output_path = "output/"+generate_etl_filename()+".json"
    """
    Loads RSQL scripts and configs from the specified location and extracts 
    attribute-level data lineage.
    """
    rsql_files, config_files, lineage_data = _build_lineage(input_glob=scripts_loc, config_ext=config_exten,output_path=output_path)
    if not rsql_files:
        raise ValueError(f"No RSQL scripts found at location: {scripts_loc}")
    
    return lineage_data

# ---------------------------------------------------------------------------
# FastAPI Endpoints
# ---------------------------------------------------------------------------

@app.get("/api/v2/lineage", response_model=LineageFull, tags=["Lineage"])
async def endpoint_get_lineage(
    scripts_loc: str = "sql_container/etl5/*.sql", 
    config_exten: str = ".yaml"
):
    """
    1. Get Lineage
    Triggers lineage extraction via file path configurations on the server.
    """
    try:
        return getLineage(scripts_loc, config_exten)
    except ValueError as ve:
        raise HTTPException(status_code=404, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))