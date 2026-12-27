from pydantic import BaseModel, ConfigDict, Field
class Resume(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str
    skills: list[str]
    years_experience: int = Field(ge=0)
