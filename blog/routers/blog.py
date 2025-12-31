from fastapi import APIRouter
from .. import schemas, models,database,oauth2
from sqlalchemy.orm import Session
from fastapi import Depends,status, HTTPException
from ..database import get_db
from ..repository import blog
from ..oauth2 import get_current_user

router = APIRouter(
    prefix="/blog",
    tags=['Blogs']
)

@router.get('/',response_model=list[schemas.showBlog])
def all(db: Session=Depends(get_db),current_user: models.User=Depends(oauth2.get_current_user)):
    blogs=blog.get_all(db)
    return blogs

@router.post('/',status_code=status.HTTP_201_CREATED)
def create(request:schemas.Blog, db: Session=Depends(get_db),current_user: models.User=Depends(oauth2.get_current_user)):
    return blog.create(request, db)

@router.delete('/{id}',status_code=status.HTTP_204_NO_CONTENT)
def destroy(id:int, db: Session=Depends(get_db),current_user: models.User=Depends(oauth2.get_current_user)):
    return blog.destroy(id, db)

@router.put('/{id}',status_code=status.HTTP_202_ACCEPTED)
def update(id:int,request: schemas.Blog, db: Session=Depends(get_db),current_user: models.User=Depends(oauth2.get_current_user)):
    return blog.update(id, request, db)  

@router.get('/{id}',status_code=200,response_model=schemas.showBlog)
def show(id:int, db: Session=Depends(get_db),current_user: models.User=Depends(oauth2.get_current_user)):
    return blog.show(id, db)
