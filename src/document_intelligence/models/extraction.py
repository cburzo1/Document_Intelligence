
from typing import Literal

from pydantic import BaseModel, Field, model_validator


class ExtractedWord(BaseModel):
    text: str = Field(min_length=1)
    page_number: int = Field(ge=1)

    x0: float
    y0: float
    x1: float
    y1: float

    confidence: float | None = Field(default=None, ge=0, le=100)

    source: Literal["native", "ocr"]

    @model_validator(mode="after")
    def validate_coordinates(self):
        if self.x1 < self.x0:
            raise ValueError("x1 cannot be less than x0")

        if self.y1 < self.y0:
            raise ValueError("y1 cannot be less than y0")

        return self


class ExtractedDocument(BaseModel):
    filename: str = Field(min_length=1)
    page_count: int = Field(ge=1)

    words: list[ExtractedWord]

    extraction_methods: list[Literal["native", "ocr"]]
