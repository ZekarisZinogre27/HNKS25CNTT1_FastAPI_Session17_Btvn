from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class PackageTruck(Base):
    __tablename__ = "package_truck"
    package_id = Column(Integer, ForeignKey("packages.id"), primary_key=True)
    truck_id = Column(Integer, ForeignKey("trucks.id"), primary_key=True)

    package = relationship("Package", back_populates="truck_associations")
    truck = relationship("Truck", back_populates="package_associations")


class Warehouse(Base):
    __tablename__ = "warehouses"
    id = Column(Integer, primary_key=True, autoincrement=True)
    warehouse_name = Column(String(100), nullable=False)
    location = Column(String(255), nullable=False)

    packages = relationship("Package", back_populates="warehouse")


class Package(Base):
    __tablename__ = "packages"
    id = Column(Integer, primary_key=True, autoincrement=True)
    package_code = Column(String(50), unique=True, nullable=False)
    weight = Column(Float, nullable=False)
    warehouse_id = Column(Integer, ForeignKey("warehouses.id"), nullable=False)

    warehouse = relationship("Warehouse", back_populates="packages")
    waybill = relationship("Waybill", back_populates="package")
    truck_associations = relationship("PackageTruck", back_populates="package")


class Waybill(Base):
    __tablename__ = "waybills"
    id = Column(Integer, primary_key=True, autoincrement=True)
    tracking_number = Column(String(100), unique=True, nullable=False)
    shipping_status = Column(String(50), nullable=False)
    package_id = Column(Integer, ForeignKey("packages.id"), unique=True, nullable=False)

    package = relationship("Package", back_populates="waybill")


class Truck(Base):
    __tablename__ = "trucks"
    id = Column(Integer, primary_key=True, autoincrement=True)
    license_plate = Column(String(20), unique=True, nullable=False)

    package_associations = relationship("PackageTruck", back_populates="truck")