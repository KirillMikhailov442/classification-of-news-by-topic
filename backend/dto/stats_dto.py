
from pydantic import BaseModel

class CategoryStatDto(BaseModel):

    name: str
    count: int
    avg_length: int

class StatsResponse(BaseModel):

    total_articles: int
    num_categories: int
    categories: list[CategoryStatDto]
