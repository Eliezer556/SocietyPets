from sqlalchemy.orm import Session
from app.db.models.pets_models import Pet
from app.schemas.pets_schemas import PetCreate, PetUpdate

# Funcion para obtener una mascota por su ID
def get_pet_by_id(db: Session, pet_id: int):
    return db.query(Pet).filter(Pet.id == pet_id).first()    

# Funcion para crear una nueva mascota
def pet_create(db: Session, pet: PetCreate): 
    db_pet = Pet(
        name=pet.name,
        age=pet.age,
        description=pet.description
    )
    try: 
        db.add(db_pet)
        db.commit()
        db.refresh(db_pet)
        return db_pet
    except Exception:
        db.rollback()
        raise

# Funcion para borrar una mascota
def pet_delete(db: Session, pet_id: int):
    db_pet = db.query(Pet).filter(Pet.id == pet_id).first()
    if db_pet:
        db.delete(db_pet)
        db.commit()
        return True
    return False

# Funcion para actualizar los datos de una mascota
def pet_update(db: Session, pet_id: int, pet_data: PetUpdate):
    db_pet = db.query(Pet).filter(Pet.id == pet_id).first()
    if db_pet:
        update_data = pet_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_pet, key, value)
        db.commit()
        db.refresh(db_pet)
    return db_pet
    
# Funcion para obtener todas las mascotas
def get_pets(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Pet).offset(skip).limit(limit).all()
    

    
    