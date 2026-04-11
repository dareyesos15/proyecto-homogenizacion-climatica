from datetime import datetime

from sqlalchemy import (
    Column,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    text,
)
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


class HomogenizationRun(Base):
    __tablename__ = "homogenization_runs"

    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(DateTime(timezone=True), nullable=False, server_default=text("NOW()"))
    input_count = Column(Integer, nullable=False)
    output_count = Column(Integer, nullable=False)

    points = relationship(
        "HomogenizedPoint",
        back_populates="run",
        cascade="all, delete-orphan",
        lazy="selectin",
    )


class HomogenizedPoint(Base):
    __tablename__ = "homogenized_points"

    id = Column(Integer, primary_key=True, index=True)
    run_id = Column(Integer, ForeignKey("homogenization_runs.id", ondelete="CASCADE"), nullable=False, index=True)
    Fecha = Column(String(16), nullable=False)
    Hora = Column(String(16), nullable=False)
    temp = Column(String(32), nullable=True)
    vel_viento = Column(String(32), nullable=True)
    dir_viento = Column(String(32), nullable=True)
    dir_rosa = Column(String(32), nullable=True)
    presion = Column(String(32), nullable=True)
    humedad = Column(String(32), nullable=True)
    ppt_cincom = Column(String(32), nullable=True)
    rad_solar = Column(String(32), nullable=True)
    evt_cincom = Column(String(32), nullable=True)

    run = relationship("HomogenizationRun", back_populates="points")
