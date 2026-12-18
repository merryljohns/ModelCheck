from pydantic import BaseModel,Field,model_validator
from typing import Annotated, Literal

class EvaluationRequest(BaseModel):
    method:Literal[
        "keyword","exact","semantic"
    ]="keyword" #default keyword method, backward compatibility  
    response: str=Field(min_length=1)
    keywords: list[
        Annotated[str,Field(min_length=1)]
    ] | None=Field(default=None,min_length=1)

    expected: str | None=Field(
        default=None,min_length=1
    )
    threshold: float=Field(
        default=0.8,ge=0,le=1
    )
    @model_validator(mode="after")
    def validate_method(self):
        if self.method=="keyword" and not self.keywords:
            raise ValueError("Keywords are required")

        if self.method in ["exact","semantic"]:
            if not self.expected or not self.expected.strip():
                raise ValueError("Expected answer is required")
        return self