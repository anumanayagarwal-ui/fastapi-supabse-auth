from fastapi import FastAPI, HTTPException, Depends
from database import supabase
from schemas import LoginRequest, SignupRequest
from auth import get_current_user
from dependencies import require_admin

app = FastAPI()


@app.get("/")
def home():
    return {"message": "FastAPI is running!"}


@app.post("/signup")
def signup(user: SignupRequest):
    try:
        response = supabase.auth.sign_up({
            "email": user.email,
            "password": user.password,
            "options": {
                "data": {
                    "name": user.name
                }
            }
        })

        return {
            "message": "Signup request successful",
            "user": response.user.id if response.user else None
        }

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/login")
def login(user: LoginRequest):
    try:
        response = supabase.auth.sign_in_with_password({
            "email": user.email,
            "password": user.password
        })

        return {
            "message": "Login successful",
            "access_token": response.session.access_token,
            "token_type": "bearer",
            "user_id": response.user.id
        }

    except Exception as e:
        print("LOGIN ERROR:", repr(e))

        raise HTTPException(
            status_code=401,
            detail="Login failed. Check terminal."
        )


@app.get("/profile")
def get_profile(current_user=Depends(get_current_user)):
    return {
        "message": "You have accessed a protected API!",
        "user_id": current_user.id,
        "email": current_user.email
    }
@app.get("/admin")
def admin_dashboard(current_user=Depends(require_admin)):
    return {
        "message": "Welcome to Admin Dashboard!",
        "admin_email": current_user.email
    }