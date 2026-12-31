from pydantic import BaseModel, Field

MAX_CODE_CHARACTERS = 100_000
MAX_REVIEW_FILES = 10


class ReviewRequest(BaseModel):
    code: str = Field(..., min_length=1, max_length=MAX_CODE_CHARACTERS)
    dateiname: str = Field(default="code.py", min_length=1, max_length=255)


class ReviewResponse(BaseModel):
    dateiname: str
    report: str
    status: str = "success"


class DateiReview(BaseModel):
    dateiname: str = Field(..., min_length=1, max_length=255)
    code: str = Field(..., min_length=1, max_length=MAX_CODE_CHARACTERS)


class MultiReviewRequest(BaseModel):
    dateien: list[DateiReview] = Field(..., min_length=1, max_length=MAX_REVIEW_FILES)


class MultiReviewResponse(BaseModel):
    reviews: list[ReviewResponse]
    dateien_gesamt: int


class PRRequest(BaseModel):
    pr_url: str = Field(..., min_length=1, max_length=2048)
