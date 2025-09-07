
from pydantic import BaseModel

class CollectRequest(BaseModel):
    channel_id: str
    use_mock: bool = True

class ThumbnailRequest(BaseModel):
    caption: str
