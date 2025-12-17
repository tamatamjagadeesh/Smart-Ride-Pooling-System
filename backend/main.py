from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import date, datetime, timedelta
from datetime import datetime, timedelta
from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware



import models
import schemas
from database import engine, get_db
from security import hash_password, verify_password

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # React dev server
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

models.Base.metadata.create_all(bind=engine)

ORG_DOMAIN = "@vitstudent.ac.in"


@app.get("/")
def home():
    return {"message": "RidePool Backend Running"}


@app.post("/register", response_model=schemas.UserResponse)
def register_user(user: schemas.UserCreate, db: Session = Depends(get_db)):

    if not user.email.endswith(ORG_DOMAIN):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only VIT student emails are allowed"
        )

    existing_user = db.query(models.User).filter(models.User.email == user.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    new_user = models.User(
        name=user.name,
        email=user.email,
        password=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


@app.post("/login")
def login_user(login: schemas.LoginRequest, db: Session = Depends(get_db)):

    user = db.query(models.User).filter(models.User.email == login.email).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    if not verify_password(login.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    return {
        "message": "Login successful",
        "user_id": user.id,
        "email": user.email
    }

@app.post("/ride/request")
def create_ride_request(
    ride: schemas.RideRequestCreate,
    db: Session = Depends(get_db)
):
    today = date.today()

    # 1️⃣ Validate user exists
    user = db.query(models.User).filter(models.User.id == ride.user_id).first()
    if not user:
        raise HTTPException(
            status_code=400,
            detail="No user found. Please register first."
        )

    # 2️⃣ Validate date within next 7 days
    if ride.ride_date < today or ride.ride_date > today + timedelta(days=7):
        raise HTTPException(
            status_code=400,
            detail="Ride date must be within the next 7 days"
        )

    new_ride = models.RideRequest(
        user_id=ride.user_id,
        pickup=ride.pickup,
        drop=ride.drop,
        ride_date=ride.ride_date,
        ride_time=ride.ride_time
    )

    db.add(new_ride)
    db.commit()
    db.refresh(new_ride)

    return {
        "message": "Ride request created successfully",
        "ride_id": new_ride.id,
        "user_id": ride.user_id
    }



@app.get("/ride/match/{ride_id}")
def match_rides(ride_id: int, db: Session = Depends(get_db)):

    base_ride = db.query(models.RideRequest).filter(
        models.RideRequest.id == ride_id
    ).first()

    if not base_ride:
        raise HTTPException(status_code=404, detail="Ride not found")

    base_dt = datetime.combine(base_ride.ride_date, base_ride.ride_time)

    start_time = base_dt - timedelta(hours=1)
    end_time   = base_dt + timedelta(hours=1)

    candidates = db.query(models.RideRequest).filter(
        models.RideRequest.ride_date == base_ride.ride_date,
        models.RideRequest.pickup == base_ride.pickup,
        models.RideRequest.drop == base_ride.drop,
        models.RideRequest.id != base_ride.id
    ).all()

    matches = []

    for r in candidates:
        r_dt = datetime.combine(r.ride_date, r.ride_time)
        if start_time <= r_dt <= end_time:
            matches.append({
                "ride_id": r.id,
                "user_id": r.user_id,
                "pickup": r.pickup,
                "drop": r.drop,
                "ride_date": str(r.ride_date),
                "ride_time": str(r.ride_time)
            })

    return {
        "base_ride": ride_id,
        "base_time": str(base_dt.time()),
        "window": {
            "from": str(start_time.time()),
            "to": str(end_time.time())
        },
        "matches_found": len(matches),
        "matches": matches
    }


@app.post("/ride/accept")
def accept_ride_match(
    data: schemas.RideAcceptRequest,
    db: Session = Depends(get_db)
):
    match = db.query(models.RideMatch).filter(
        models.RideMatch.id == data.match_id
    ).first()

    if not match:
        raise HTTPException(404, "Match not found")

    if data.ride_id == match.ride_a_id:
        match.ride_a_accepted = data.accepted
    elif data.ride_id == match.ride_b_id:
        match.ride_b_accepted = data.accepted
    else:
        raise HTTPException(400, "Invalid ride")

    # ✅ Mutual acceptance
    if match.ride_a_accepted and match.ride_b_accepted:
        match.confirmed = True

        ride_a = db.query(models.RideRequest).get(match.ride_a_id)
        ride_b = db.query(models.RideRequest).get(match.ride_b_id)

        create_notification(
            db,
            ride_a.user_id,
            "Your ride has been confirmed!"
        )

        create_notification(
            db,
            ride_b.user_id,
            "Your ride has been confirmed!"
        )


    db.commit()

    return {
        "match_id": match.id,
        "ride_a_accepted": match.ride_a_accepted,
        "ride_b_accepted": match.ride_b_accepted,
        "confirmed": match.confirmed
    }




@app.post("/ride/match/request")
def create_match_request(
    data: schemas.RideMatchCreate,
    db: Session = Depends(get_db)
):
    existing = db.query(models.RideMatch).filter(
        (
            (models.RideMatch.ride_a_id == data.ride_a_id) &
            (models.RideMatch.ride_b_id == data.ride_b_id)
        ) |
        (
            (models.RideMatch.ride_a_id == data.ride_b_id) &
            (models.RideMatch.ride_b_id == data.ride_a_id)
        )
    ).first()

    if existing:
        raise HTTPException(400, "Match already exists")

    match = models.RideMatch(
        ride_a_id=data.ride_a_id,
        ride_b_id=data.ride_b_id,
        ride_a_accepted=False,
        ride_b_accepted=False,
        confirmed=False
    )

    db.add(match)
    db.commit()
    db.refresh(match)

    return {
        "match_id": match.id,
        "status": "PENDING"
    }


@app.get("/ride/match/profile/{ride_id}")
def view_matched_user(ride_id: int, db: Session = Depends(get_db)):
    ride = db.query(models.RideRequest).filter(models.RideRequest.id == ride_id).first()
    if not ride:
        raise HTTPException(404, "Ride not found")

    user = db.query(models.User).filter(models.User.id == ride.user_id).first()

    return {
        "name": user.name,
        "email": user.email,   # optional (can mask later)
        # future: gender, dept, rating
    }


@app.get("/ride/confirmed/{match_id}")
def get_confirmed_ride(match_id: int, db: Session = Depends(get_db)):

    match = db.query(models.RideMatch).filter(
        models.RideMatch.id == match_id,
        models.RideMatch.confirmed == True
    ).first()

    if not match:
        raise HTTPException(404, "Confirmed match not found")

    ride_a = db.query(models.RideRequest).filter(
        models.RideRequest.id == match.ride_a_id
    ).first()

    ride_b = db.query(models.RideRequest).filter(
        models.RideRequest.id == match.ride_b_id
    ).first()

    user_a = db.query(models.User).filter(models.User.id == ride_a.user_id).first()
    user_b = db.query(models.User).filter(models.User.id == ride_b.user_id).first()

    return {
        "match_id": match.id,
        "confirmed": match.confirmed,
        "ride_a": {
            "ride_id": ride_a.id,
            "user_id": user_a.id,
            "name": user_a.name,
            "email": user_a.email,
            "pickup": ride_a.pickup,
            "drop": ride_a.drop,
            "date": str(ride_a.ride_date),
            "time": str(ride_a.ride_time)
        },
        "ride_b": {
            "ride_id": ride_b.id,
            "user_id": user_b.id,
            "name": user_b.name,
            "email": user_b.email,
            "pickup": ride_b.pickup,
            "drop": ride_b.drop,
            "date": str(ride_b.ride_date),
            "time": str(ride_b.ride_time)
        }
    }

@app.post("/ride/cancel/{ride_id}")
def cancel_ride(
    ride_id: int,
    user_id: int,
    db: Session = Depends(get_db)
):
    ride = db.query(models.RideRequest).filter(
        models.RideRequest.id == ride_id
    ).first()

    if not ride:
        raise HTTPException(404, "Ride not found")

    if ride.user_id != user_id:
        raise HTTPException(403, "You can cancel only your own ride")

    if ride.cancelled:
        raise HTTPException(400, "Ride already cancelled")

    # Mark cancelled
    ride.cancelled = True

    # Find matches involving this ride
    matches = db.query(models.RideMatch).filter(
        (models.RideMatch.ride_a_id == ride_id) |
        (models.RideMatch.ride_b_id == ride_id)
    ).all()

    for m in matches:
        m.confirmed = False

        # Identify the OTHER ride
        other_ride_id = (
            m.ride_b_id if m.ride_a_id == ride_id else m.ride_a_id
        )

        other_ride = db.query(models.RideRequest).get(other_ride_id)

        create_notification(
            db,
            other_ride.user_id,
            "The other user has cancelled the ride."
        )

    db.commit()

    return {
        "message": "Ride cancelled successfully",
        "ride_id": ride_id
    }


def create_notification(db, user_id: int, message: str):
    notification = models.Notification(
        user_id=user_id,
        message=message
    )
    db.add(notification)



@app.get("/notifications/{user_id}")
def get_notifications(user_id: int, db: Session = Depends(get_db)):
    notifications = db.query(models.Notification).filter(
        models.Notification.user_id == user_id
    ).order_by(models.Notification.created_at.desc()).all()

    return notifications

