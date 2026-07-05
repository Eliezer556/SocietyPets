from pydantic import BaseModel, Field
from typing import Optional

class PetBase(BaseModel):
    name: str = Field(..., example="Buddy", max_length=50)
    age: int = Field(..., example=3, ge=0, le=50, description="edad obligatoria entre 0 y 50 años")
    species: str = Field(..., example="Dog", max_length=30)
    description: Optional[str] = Field(None, example="Friendly and playful")
    
class PetCreate(PetBase):
    pass

class PetResponse(PetBase):
    id: int
    is_adopted: bool 
    owner_id: Optional[int] = None

    class Config:
        orm_mode = True

class PetUpdate(BaseModel):
    name: Optional[str] = Field(None, example="Buddy", max_length=50)
    age: Optional[int] = Field(None, example=4, ge=0, le=50)
    species: Optional[str] = Field(None, example="Dog", max_length=30)
    description: Optional[str] = Field(None, example="Much more playful now")

    