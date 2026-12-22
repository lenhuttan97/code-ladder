# module: settings as a dependency
from typing import Annotated

from fastapi import Depends, FastAPI

from settings import Settings, get_settings

app = FastAPI()


@app.get("/config")
def public_config(settings: Annotated[Settings, Depends(get_settings)]) -> dict[str, object]:
    return {"page_size": settings.page_size, "environment": settings.environment}
