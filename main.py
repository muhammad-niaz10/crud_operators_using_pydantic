from fastapi import FastAPI,HTTPException
import json
from pydantic import BaseModel,validator,Field,EmailStr


app = FastAPI()
import re



class adding_user(BaseModel):
    name:str=Field(min_length=4,max_length=20)
    father_name:str=Field(min_length=4,max_length=20)
    phone:str
    email:EmailStr
    age:int=Field(gt=17)
    review:str

    @validator("phone")
    def phone_number(cls,value):
        if not re.fullmatch(r"^03\d{9}$",value):
            raise ValueError("must be a valid pakistani number starts with 03 and must contain 11 digits")
        return value

    @validator("name")
    def user_name(cls,value):
        if not re.fullmatch(r"[A-Za-z ]+",value):
            raise ValueError("must contain only charcaters")
        return value

    @validator("father_name")
    def user_father_name(cls,value):
        if not re.fullmatch(r"[A-Za-z ]+",value):
            raise ValueError("must contain only charcaters")
        return value





from typing import Optional

class updating_user(BaseModel):
    name: Optional[str] = Field(None, min_length=4, max_length=20, example=None)
    father_name: Optional[str] = Field(None, min_length=4, max_length=20, example=None)
    phone: Optional[str] = Field(None, example=None)
    email: Optional[EmailStr] = Field(None, example=None)
    age: Optional[int] = Field(None, gt=17, example=None)
    review: Optional[str] = Field(None, example=None)

    @validator("name")
    def name_must_be_letters(cls,value):
        if not re.fullmatch(r"[A-Za-z ]+",value):
            raise ValueError("name must be characters")
        return value

    @validator("father_name")
    def user_father_name(cls,value):
        if not re.fullmatch(r"[A-Za-z ]+",value):
            raise ValueError("must contain only charcaters")
        return value
    
    @validator("phone")
    def name_must_be_letters(cls,value):
        if not re.fullmatch(r"^03\d{9}$",value):
            raise ValueError("must be a valid pakistani number starts with 03 and must contain 11 digits")
        return value







def load_data():
    with open("user.json","r") as f:
        return json.load(f)


def save_data(user):
    with open("user.json","w") as f:
        return json.dump(user,f)







@app.get("/")
def home():
    return load_data()




@app.get("/get_user/{id}")
def get_user(id:int):
    user = load_data()
    for i in user:
        if i["id"] == id:
            
            count_upper_case=0
            count_special_characters=0
            for r in i["review"]:
                if r.isupper():
                    count_upper_case+=1
                elif not r.isalnum()  and r != " ":
                    count_special_characters+=1
                
            return (f"""user data : {i}
            review is : {i["review"]}
            length of the review is : {len("".join(i["review"].split()))} 
            total words are : {len(i["review"].split())}
            special characters are : {count_special_characters} 
            upper cases are : {count_upper_case}""")
    
    raise HTTPException(status_code=404, detail="User not found")
    

with open("analyze.json","r") as f:
    data = json.load(f)

@app.get("/analyze_user/{id}")
def analyze_user(id:int):
    users = load_data()
    count_upper=0
    count_special=0
    length_of_text=0
    for u in users:
        if u["id"] == id:
            length_of_text=len("".join(u["review"].split()))
            for r in u["review"]:
                if r.isupper():
                    count_upper +=1
                elif not r.isalnum() and r != " ":
                    count_special+=1
            users_text_analyzer={

                "id":id,
                "text":u["review"],
                "upper case":count_upper,
                "special characters":count_special,
                "length of text":length_of_text
        }
            if (d["id"]!=id for d in data):
                data.append(users_text_analyzer)
                with open("analyze.json","w") as f:
                    json.dump(data,f)

            return users_text_analyzer

    raise HTTPException(status_code=404, detail="User not found")

    











@app.post("/add_user")
def add_user(newuser:adding_user):
    user=load_data()
    new_user={
        "id":max([i["id"] for i in user],default=0)+1,
        **newuser.dict()
    }
    user.append(new_user)
    save_data(user)

    return load_data()


@app.delete("/delete_user/{id}")
def delete_user(id:int):
    user = load_data()
    for i in user:
        if i["id"] == id:
            user.remove(i)
            save_data(user)
            
            return (f"the user with id : {i["id"]} has been deleted {i}")

    return (f"user with id : {id} not found here are the total users {load_data()}")



@app.put("/update_user/{id}")
def update_user(id:int,user_model:updating_user):
    user = load_data()

    
    for i in user:
        if i["id"] == id:
            
            if user_model is None:
                return {"message": "No update data provided"}
                
            updated_user=user_model.dict(exclude_unset=True)

            i.update(updated_user)
            save_data(user)
            return load_data()  
    
    return (f"user with id : {id} not found")
