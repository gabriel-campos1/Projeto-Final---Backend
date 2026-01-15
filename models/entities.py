import enum
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Enum, Boolean, UniqueConstraint
from sqlalchemy.orm import relationship
from core.database import Base


class UserRole(str, enum.Enum):
    ADMIN = "ADMIN"
    RESPONSIBLE = "RESPONSIBLE"
    STUDENT = "STUDENT"


class TravelStatus(str, enum.Enum):
    OPEN = "ABERTA"
    CLOSED = "ENCERRADA"
    CANCELLED = "CANCELADA"


class AttendanceStatus(str, enum.Enum):
    CONFIRMED = "CONFIRMADO"
    PENDING = "PENDENTE"
    CANCELLED = "CANCELADO"


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)
    phone = Column(String)
    role = Column(Enum(UserRole), default=UserRole.STUDENT)
    is_active = Column(Boolean, default=True)


class Bus(Base):
    __tablename__ = "buses"
    id = Column(Integer, primary_key=True, index=True)
    plate = Column(String, unique=True, nullable=False)
    capacity = Column(Integer, nullable=False)


class Route(Base):
    __tablename__ = "routes"
    id = Column(Integer, primary_key=True, index=True)
    origin = Column(String, nullable=False)
    destination = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)


class Travel(Base):
    __tablename__ = "travels"
    id = Column(Integer, primary_key=True, index=True)
    date_time = Column(DateTime, nullable=False)
    bus_id = Column(Integer, ForeignKey("buses.id"))
    route_id = Column(Integer, ForeignKey("routes.id"))
    status = Column(Enum(TravelStatus), default=TravelStatus.OPEN)

    bus = relationship("Bus")
    route = relationship("Route")


class Attendance(Base):
    __tablename__ = "attendances"
    id = Column(Integer, primary_key=True, index=True)
    travel_id = Column(Integer, ForeignKey("travels.id"))
    student_id = Column(Integer, ForeignKey("users.id"))
    status = Column(Enum(AttendanceStatus), default=AttendanceStatus.PENDING)
    confirmed_at = Column(DateTime, nullable=True)
    confirmed_by_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    is_waitlist = Column(Boolean, default=False)

    travel = relationship("Travel")
    student = relationship("User", foreign_keys=[student_id])
    confirmed_by = relationship("User", foreign_keys=[confirmed_by_id])

    __table_args__ = (UniqueConstraint('travel_id', 'student_id', name='_student_travel_uc'),)