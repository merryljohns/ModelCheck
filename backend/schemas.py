from pydantic import BaseModel,Field
from typing import Annotated
class EvaluationRequest(BaseModel):
    response: str = Field(min_length=1)
    keywords: list[Annotated[str,Field(min_length=1)]]= Field(min_length=1)