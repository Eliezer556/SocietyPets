from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

# Conexion a la infrasturctura:
from app.db.session import get_db
# Importar los schemas
from app.schemas.pets_schemas import PetResponse, PetCreate, PetUpdate
# Importar las funciones CRUD
from app.crud import pets_crud

router =  APIRouter(prefix="/pets", tags=["Pets"])

@router.post("/", response_model=PetResponse, status_code=status.HTTP_201_CREATED)
async def create_new_pet(pet_in: PetCreate, db: Session = Depends(get_db)):
    return pets_crud.pet_create(db=db, pet=pet_in)

@router.delete("/{pet_id}", status_code=status.HTTP_200_OK)
async def delete_pet(pet_id: int, db: Session = Depends(get_db)):
    success = pets_crud.pet_delete(db=db, pet=pet_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No se pudo eliminar la mascota, no existe el ID"
        )
    
    return {"detail": "Mascota eliminada correctamente"}

@router.put("/{pet_id}", response_model=PetResponse, status_code=status.HTTP_200_OK)
async def update_pet(pet_id: int, pet_in: PetUpdate, db: Session = Depends(get_db)):
    db_pet = pets_crud.pet_update(db=db, pet_id=pet_id, pet_data=pet_in)
    if not db_pet:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,  
            detail="No se pudo actualizar la mascota, no existe el ID"
        )
    return db_pet

@router.get("/{pet_id}", response_model=PetResponse, status_code=status.HTTP_200_OK)
async def read_pet_id(pet_id: int, db: Session = Depends(get_db)):
    db_pet = pets_crud.get_pet_by_id(db=db, pet_id=pet_id)
    if not db_pet:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No se pudo encontrar la mascota, no existe el ID"
        )
    return db_pet    
    
@router.get('/', response_model=List[PetResponse], status_code=status.HTTP_200_OK)
async def read_pets(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    return pets_crud.get_pets(db=db, skip=skip, limit=limit)