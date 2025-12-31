from fastapi import APIRouter,Depends,status
from .. import schemas
from sqlalchemy.orm import Session
from ..database import get_db
from ..repository import user 

router=APIRouter(
     prefix="/user",
    tags=['Users']
)

@router.post('/',response_model=schemas.ShowUser,status_code=status.HTTP_201_CREATED)
def create_user(request:schemas.User, db: Session=Depends(get_db)):
        return user.create(request, db)

@router.get('/{id}',response_model=schemas.ShowUser,status_code=200)
def show_user(id, db: Session=Depends(get_db),):
    return user.show(id, db)