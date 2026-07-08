from database import *
from model import *
from schema import *
from user_service import *
from fastapi import FastAPI,HTTPException,status,Depends,Path,Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from datetime import datetime
from fastapi.encoders import jsonable_encoder

app = FastAPI()

def get_db():
    db=LocalSession()
    try:
        yield db
    finally:
        db.close()
    
Base.metadata.create_all(bind = engine)

def create_response(
        status_code:int,
        message:str,
        error = None,
        data = None,
        path = ""
):
    return JSONResponse(
        status_code=status_code,
        content={
            "status_code": status_code,
            "message":message,
            "error":error,
            "data":data,
            "timestamp":datetime.utcnow().isoformat(),
            "path": path
        }
    )


@app.exception_handler(RequestValidationError)

def request_validation_handler(request:Request,exc:RequestValidationError):
    return create_response(
        status_code=422,
        message="Du lieu khong hop le",
        error=exc.errors,
        path=request.url.path
    )

@app.exception_handler(HTTPException)

def http_exception_handler(request:Request,exc:HTTPException):
    return create_response(
        status_code=exc.status_code,
        message=exc.detail,
        path = request.url.path
    )


@app.exception_handler(Exception)

def exception_handler(request:Request,exc:Exception):
    print(f"[INTERNAL SERVER ERROR] Path: {request.url.path} | {str(exc)}")
    return create_response(
        status_code=500,
        message="Server gap su co vui long thu lai sau",
        path=request.url.path
    )
@app.get("/documents",response_model=DocumentShowResponse,status_code=status.HTTP_200_OK)

def show_all_document(db:Session = Depends(get_db)):
    return{
        "message": "Lay du lieu thanh cong",
        "data":show_all(db)
    }

@app.post("/documents",response_model=DocumentAddResponse,status_code=status.HTTP_201_CREATED)
def add_new_document(new_document:LearningDocuments,db:Session = Depends(get_db)):
    check = add_document(new_document,db)
    if check is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail= "Da ton tai duong dan nay"
        )
    return{
        "message": "Them thanh cong",
        "data": check
    }


@app.put("/documents/{document_id}",response_model=DocumentUpdateResponse,status_code=status.HTTP_200_OK)

def update_information(update_document:LearningDocuments,document_id:int = Path(...),db:Session = Depends(get_db)):
    check = update_learning_document(document_id,update_document,db)
    if check is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail= "Khong tim thay tai lieu co id tuong tu"
        )
    return{
        "message": "Cap nhat du lieu thanh cong",
        "data":check
    }

@app.delete("/documents/{document_id}",response_model=DocumentRemoveResponse,status_code=status.HTTP_200_OK)

def update_information(document_id:int = Path(...),db:Session = Depends(get_db)):
    check = remove_document(document_id,db)
    if check is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail= "Khong tim thay tai lieu co id tuong tu"
        )
    return{
        "message": "Xoa du lieu thanh cong",
        "data":check
    }
