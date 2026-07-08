from pydantic import BaseModel,Field,ConfigDict

class LearningDocuments(BaseModel):
    title:str = Field(...)
    link:str = Field(...)
    category:str = Field(...)

class Response(BaseModel):
    id:int
    title:str 
    link:str
    category:str 
    model_config = ConfigDict(from_attributes=True)

class DocumentUpdateResponse(BaseModel):
    message: str
    data: Response

class DocumentRemoveResponse(BaseModel):
    message:str
    data:Response

class DocumentAddResponse(BaseModel):
    message: str
    data: Response

class DocumentShowResponse(BaseModel):
    message: str
    data: list[Response]