from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base, engine


class PackageTruckModel(Base):
    __tablename__ = 'package_truck'

    package_id = Column(Integer, ForeignKey('packages.id'), primary_key=True)
    truck_id = Column(Integer, ForeignKey('trucks.id'), primary_key=True)


class WarehouseModel(Base):
    __tablename__ = 'warehouses'

    id = Column(Integer, primary_key=True, autoincrement=True)
    warehouse_name = Column(String(100), nullable=False)
    location = Column(String(255), nullable=False)

    packages = relationship('PackageModel', back_populates='warehouse', cascade='all, delete-orphan')


class PackageModel(Base):
    __tablename__ = 'packages'

    id = Column(Integer, primary_key=True, autoincrement=True)
    package_code = Column(String(50), unique=True, nullable=False)
    weight = Column(Float, nullable=False)
    warehouse_id = Column(Integer, ForeignKey('warehouses.id'), nullable=False)

    warehouse = relationship('WarehouseModel', back_populates='packages')
    
    waybill = relationship('WaybillModel', back_populates='package', uselist=False)
    
    trucks = relationship('TruckModel', secondary='package_truck', back_populates='packages')

class WaybillModel(Base):
    __tablename__ = 'waybills'

    id = Column(Integer, primary_key=True, autoincrement=True)
    tracking_number = Column(String(50), unique=True, nullable=False)
    shipping_status = Column(String(50), nullable=False, default='PENDING')
    package_id = Column(Integer, ForeignKey('packages.id'), unique=True, nullable=False)

    package = relationship('PackageModel', back_populates='waybill')


class TruckModel(Base):
    __tablename__ = 'trucks'

    id = Column(Integer, primary_key=True, autoincrement=True)
    license_plate = Column(String(20), unique=True, nullable=False)

    packages = relationship('PackageModel', secondary='package_truck', back_populates='trucks')
