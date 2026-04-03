from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String, nullable=True)
    password = Column(String, nullable=True)
    role = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text("now()"))


class ApiKeys(Base):
    __tablename__ = "api_keys"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, nullable=True)
    key_hash = Column(String, nullable=True)
    label = Column(String, nullable=True)
    is_revoked = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text("now()"))


class ProxyTargets(Base):
    __tablename__ = "proxy_targets"

    id = Column(Integer, primary_key=True, autoincrement=True)
    base_url = Column(String, nullable=True)
    health_path = Column(String, nullable=True)
    is_active = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text("now()"))


class ProxyRules(Base):
    __tablename__ = "proxy_rules"

    id = Column(Integer, primary_key=True, autoincrement=True)
    target_id = Column(Integer, nullable=True)
    path_pattern = Column(String, nullable=True)
    limit_count = Column(Integer, nullable=True)
    window_sec = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text("now()"))


class TrafficLogs(Base):
    __tablename__ = "traffic_logs"

    id = Column(Integer, primary_key=True, autoincrement=True)
    rule_id = Column(Integer, nullable=True)
    api_key_id = Column(Integer, nullable=True)
    status_code = Column(Integer, nullable=True)
    latency_ms = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text("now()"))


