from enum import StrEnum

from pydantic import BaseModel, Field, field_validator

from app.domain.battles import validate_categories


class VoteCategoryDto(StrEnum):
    vibe = "vibe"
    value = "value"
    usefulness = "usefulness"


class ImageUploadIntentRequest(BaseModel):
    filename: str
    content_type: str = Field(pattern=r"^image/")
    size_bytes: int = Field(gt=0)


class ImageUploadIntentResponse(BaseModel):
    image_id: str
    object_key: str
    upload_url: str
    public_url: str | None = None


class BattleCreateRequest(BaseModel):
    group_id: str
    title: str
    categories: list[VoteCategoryDto] = [
        VoteCategoryDto.vibe,
        VoteCategoryDto.value,
        VoteCategoryDto.usefulness,
    ]

    @field_validator("categories")
    @classmethod
    def check_categories(cls, categories: list[VoteCategoryDto]) -> list[VoteCategoryDto]:
        validate_categories(categories)
        return categories


class VoteRequest(BaseModel):
    category: VoteCategoryDto
    selected_entry_id: str
