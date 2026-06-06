from sqlalchemy import create_engine, Integer, String, Column, Float
from sqlalchemy.orm import declarative_base, sessionmaker
from jose import jwt
from fastapi import FastAPI
from pydantic import BaseModel
import random
import time

app = FastAPI()

engine = create_engine(
    "sqlite:///data.db",
    connect_args={"check_same_thread": False}
)

Base = declarative_base()

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

SECRET = "Gautam"

class OTP(Base):

    __tablename__ = "otp"

    mail = Column(
        String,
        primary_key=True
    )

    ot_p = Column(
        Integer
    )

    created_at = Column(
        Float
    )

Base.metadata.create_all(bind=engine)

class VerifyOTP(BaseModel):
    otp: int

otp = random.randint(1000, 9999)
email = "gk3444"

db = SessionLocal()

existing = db.query(OTP).filter(
    OTP.mail == email
).first()

if existing:

    existing.ot_p = otp
    existing.created_at = time.time()

else:

    user = OTP(
        mail=email,
        ot_p=otp,
        created_at=time.time()
    )

    db.add(user)

db.commit()

print(f"OTP Generated: {otp}")

def verify_token(token):

    try:

        jwt.decode(
            token,
            SECRET,
            algorithms=["HS256"]
        )

        return True

    except Exception:

        return False

@app.post("/verify")
def verify(data: VerifyOTP):

    db = SessionLocal()

    record = db.query(OTP).filter(
        OTP.mail == email
    ).first()

    if record is None:

        db.close()

        return {
            "message": "Email Not Found"
        }

    now = time.time()

    if now - record.created_at > 300:

        db.close()

        return {
            "message": "OTP Expired"
        }

    if data.otp == record.ot_p:

        token = jwt.encode(
            {
                "username": "Gautam"
            },
            SECRET,
            algorithm="HS256"
        )

        db.close()

        return {
            "token": token
        }

    db.close()

    return {
        "message": "Wrong OTP"
    }

@app.get("/token")
def token_check(token: str):

    try:

        data = jwt.decode(
            token,
            SECRET,
            algorithms=["HS256"]
        )

        return {
            "data": data
        }

    except Exception:

        return {
            "message": "Invalid Token"
        }