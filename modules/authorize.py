import json
import secrets
import hashlib
import os

USERS_DATA="D:/ASD Academy/Python Project/data/users.json"
SESSION={"logged_in_user":None}

def load_users():

    if not os.path.exists(USERS_DATA):
        return{}
    with open(USERS_DATA, "r") as f:
        return json.load(f)

    
def save_users(users):
    with open(USERS_DATA,"w") as f:
        json.dump(users,f)

def hash_password(password,salt=None):
    if not salt:
        salt=secrets.token_hex(16)
    hashed=hashlib.sha256((password+salt).encode()).hexdigest()
    return hashed, salt

def register_user(username,password):
    users=load_users()
    if username in users:
        return False
    
    hashed, salt= hash_password(password)
    users[username]={"password":hashed, "salt":salt}
    save_users(users)
    return True

def auth_user(username,password):
    users=load_users()
    if username not in users:
        return False
    stored=users[username]
    hashed, _ =hash_password(password,stored["salt"])
    return hashed==stored["password"]

def start_session(username):
    SESSION["Logged_in_user"]=username

def end_session(username):
    SESSION["Logged_out_user"]=None



