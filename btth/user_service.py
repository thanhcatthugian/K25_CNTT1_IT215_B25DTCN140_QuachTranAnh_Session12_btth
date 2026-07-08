from model import *
from schema import *
from sqlalchemy.orm import Session


def update_learning_document(document_id:int,update_document:LearningDocuments,db:Session):
    check = db.query(Documents).filter(Documents.id==document_id).first()
    if check:
        check.category = update_document.category
        check.title = update_document.title
        check.link = update_document.link
        db.commit()
        db.refresh(check)
        return check
    return None

def add_document(new_document:LearningDocuments,db:Session):
    check = db.query(Documents).filter(Documents.link==new_document.link).first()
    if check:
        return None
    totally_new = Documents(
        title = new_document.title,
        link = new_document.link,
        category = new_document.category
    )
    db.add(totally_new)
    db.commit()
    db.refresh(totally_new)
    return totally_new

def remove_document(document_id:int,db:Session):
    check = db.query(Documents).filter(Documents.id==document_id).first()
    result = db.query(Documents).filter(Documents.id==document_id).first()

    if check:
        db.delete(check)
        db.commit()
        return result
    return None

def show_all(db:Session):
    return db.query(Documents).all()