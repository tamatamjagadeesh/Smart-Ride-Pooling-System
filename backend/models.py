from sqlalchemy import Column, Integer, String, Date, Time, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)


class RideRequest(Base):
    __tablename__ = "ride_requests"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    pickup = Column(String, nullable=False)
    drop = Column(String, nullable=False)
    ride_date = Column(Date, nullable=False)
    ride_time = Column(Time, nullable=False)
    cancelled = Column(Boolean, default=False)


class RideMatch(Base):
    __tablename__ = "ride_matches"

    id = Column(Integer, primary_key=True)
    ride_a_id = Column(Integer, ForeignKey("ride_requests.id"))
    ride_b_id = Column(Integer, ForeignKey("ride_requests.id"))
    ride_a_accepted = Column(Boolean, default=False)
    ride_b_accepted = Column(Boolean, default=False)
    confirmed = Column(Boolean, default=False)


class RideAcceptance(Base):
    __tablename__ = "ride_acceptances"

    id = Column(Integer, primary_key=True, index=True)
    base_ride_id = Column(Integer, ForeignKey("ride_requests.id"))
    matched_ride_id = Column(Integer, ForeignKey("ride_requests.id"))
    base_user_accepted = Column(Boolean, default=False)
    matched_user_accepted = Column(Boolean, default=False)
    status = Column(String, default="PENDING")

from sqlalchemy import Column, Integer, String, Boolean, DateTime
from datetime import datetime

class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    message = Column(String, nullable=False)
    is_read = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)



