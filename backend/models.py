from pydantic import BaseModel, Field


class ReviewRequest(BaseModel):
    code: str = Field(..., max_length=100_000)
    dateiname: str = Field(default="code.py", max_length=200)


class ReviewResponse(BaseModel):
    dateiname: str
    report: str
    status: str = "success"


class DateiReview(BaseModel):
    dateiname: str = Field(..., max_length=200)
    code: str = Field(..., max_length=100_000)


class MultiReviewRequest(BaseModel):
    dateien: list[DateiReview]


class MultiReviewResponse(BaseModel):
    reviews: list[ReviewResponse]
    dateien_gesamt: int


class PRRequest(BaseModel):
    pr_url: str = Field(..., max_length=500)
