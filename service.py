from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_traffic_logs(request: Request, db: Session):

    query = db.query(models.TrafficLogs)

    traffic_logs_all = query.all()
    traffic_logs_all = (
        [new_data.to_dict() for new_data in traffic_logs_all]
        if traffic_logs_all
        else traffic_logs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"traffic_logs_all": traffic_logs_all},
    }
    return res


async def get_traffic_logs_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.TrafficLogs)
    query = query.filter(and_(models.TrafficLogs.id == id))

    traffic_logs_one = query.first()

    traffic_logs_one = (
        (
            traffic_logs_one.to_dict()
            if hasattr(traffic_logs_one, "to_dict")
            else vars(traffic_logs_one)
        )
        if traffic_logs_one
        else traffic_logs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"traffic_logs_one": traffic_logs_one},
    }
    return res


async def post_traffic_logs(
    request: Request,
    db: Session,
    raw_data: schemas.PostTrafficLogs,
):
    rule_id: Union[int, float] = raw_data.rule_id
    api_key_id: Union[int, float] = raw_data.api_key_id
    status_code: Union[int, float] = raw_data.status_code
    latency_ms: Union[int, float] = raw_data.latency_ms
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "rule_id": rule_id,
        "api_key_id": api_key_id,
        "latency_ms": latency_ms,
        "status_code": status_code,
        "created_at_dt": created_at_dt,
    }
    new_traffic_logs = models.TrafficLogs(**record_to_be_added)
    db.add(new_traffic_logs)
    db.commit()
    # db.refresh(new_traffic_logs)
    traffic_logs_inserted_record = new_traffic_logs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"traffic_logs_inserted_record": traffic_logs_inserted_record},
    }
    return res


async def put_traffic_logs_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTrafficLogsId,
):
    id: Union[int, float] = raw_data.id
    rule_id: Union[int, float] = raw_data.rule_id
    api_key_id: Union[int, float] = raw_data.api_key_id
    status_code: Union[int, float] = raw_data.status_code
    latency_ms: Union[int, float] = raw_data.latency_ms
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.TrafficLogs)
    query = query.filter(and_(models.TrafficLogs.id == id))
    traffic_logs_edited_record = query.first()

    if traffic_logs_edited_record:
        for key, value in {
            "id": id,
            "rule_id": rule_id,
            "api_key_id": api_key_id,
            "latency_ms": latency_ms,
            "status_code": status_code,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(traffic_logs_edited_record, key, value)

        db.commit()

        # db.refresh(traffic_logs_edited_record)

        traffic_logs_edited_record = (
            traffic_logs_edited_record.to_dict()
            if hasattr(traffic_logs_edited_record, "to_dict")
            else vars(traffic_logs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"traffic_logs_edited_record": traffic_logs_edited_record},
    }
    return res


async def delete_traffic_logs_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.TrafficLogs)
    query = query.filter(and_(models.TrafficLogs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        traffic_logs_deleted = record_to_delete.to_dict()
    else:
        traffic_logs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"traffic_logs_deleted": traffic_logs_deleted},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_proxy_targets(request: Request, db: Session):

    query = db.query(models.ProxyTargets)

    proxy_targets_all = query.all()
    proxy_targets_all = (
        [new_data.to_dict() for new_data in proxy_targets_all]
        if proxy_targets_all
        else proxy_targets_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"proxy_targets_all": proxy_targets_all},
    }
    return res


async def get_proxy_targets_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ProxyTargets)
    query = query.filter(and_(models.ProxyTargets.id == id))

    proxy_targets_one = query.first()

    proxy_targets_one = (
        (
            proxy_targets_one.to_dict()
            if hasattr(proxy_targets_one, "to_dict")
            else vars(proxy_targets_one)
        )
        if proxy_targets_one
        else proxy_targets_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"proxy_targets_one": proxy_targets_one},
    }
    return res


async def post_proxy_targets(
    request: Request,
    db: Session,
    raw_data: schemas.PostProxyTargets,
):
    base_url: str = raw_data.base_url
    health_path: str = raw_data.health_path
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "base_url": base_url,
        "is_active": is_active,
        "health_path": health_path,
        "created_at_dt": created_at_dt,
    }
    new_proxy_targets = models.ProxyTargets(**record_to_be_added)
    db.add(new_proxy_targets)
    db.commit()
    # db.refresh(new_proxy_targets)
    proxy_targets_inserted_record = new_proxy_targets.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"proxy_targets_inserted_record": proxy_targets_inserted_record},
    }
    return res


async def put_proxy_targets_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProxyTargetsId,
):
    id: Union[int, float] = raw_data.id
    base_url: str = raw_data.base_url
    health_path: str = raw_data.health_path
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ProxyTargets)
    query = query.filter(and_(models.ProxyTargets.id == id))
    proxy_targets_edited_record = query.first()

    if proxy_targets_edited_record:
        for key, value in {
            "id": id,
            "base_url": base_url,
            "is_active": is_active,
            "health_path": health_path,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(proxy_targets_edited_record, key, value)

        db.commit()

        # db.refresh(proxy_targets_edited_record)

        proxy_targets_edited_record = (
            proxy_targets_edited_record.to_dict()
            if hasattr(proxy_targets_edited_record, "to_dict")
            else vars(proxy_targets_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"proxy_targets_edited_record": proxy_targets_edited_record},
    }
    return res


async def get_api_keys(request: Request, db: Session):

    query = db.query(models.ApiKeys)

    api_keys_all = query.all()
    api_keys_all = (
        [new_data.to_dict() for new_data in api_keys_all]
        if api_keys_all
        else api_keys_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"api_keys_all": api_keys_all},
    }
    return res


async def get_api_keys_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ApiKeys)
    query = query.filter(and_(models.ApiKeys.id == id))

    api_keys_one = query.first()

    api_keys_one = (
        (
            api_keys_one.to_dict()
            if hasattr(api_keys_one, "to_dict")
            else vars(api_keys_one)
        )
        if api_keys_one
        else api_keys_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"api_keys_one": api_keys_one},
    }
    return res


async def post_api_keys(
    request: Request,
    db: Session,
    raw_data: schemas.PostApiKeys,
):
    user_id: Union[int, float] = raw_data.user_id
    key_hash: str = raw_data.key_hash
    label: str = raw_data.label
    is_revoked: Union[int, float] = raw_data.is_revoked
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "label": label,
        "user_id": user_id,
        "key_hash": key_hash,
        "is_revoked": is_revoked,
        "created_at_dt": created_at_dt,
    }
    new_api_keys = models.ApiKeys(**record_to_be_added)
    db.add(new_api_keys)
    db.commit()
    # db.refresh(new_api_keys)
    api_keys_inserted_record = new_api_keys.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"api_keys_inserted_record": api_keys_inserted_record},
    }
    return res


async def put_api_keys_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutApiKeysId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    key_hash: str = raw_data.key_hash
    label: str = raw_data.label
    is_revoked: Union[int, float] = raw_data.is_revoked
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ApiKeys)
    query = query.filter(and_(models.ApiKeys.id == id))
    api_keys_edited_record = query.first()

    if api_keys_edited_record:
        for key, value in {
            "id": id,
            "label": label,
            "user_id": user_id,
            "key_hash": key_hash,
            "is_revoked": is_revoked,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(api_keys_edited_record, key, value)

        db.commit()

        # db.refresh(api_keys_edited_record)

        api_keys_edited_record = (
            api_keys_edited_record.to_dict()
            if hasattr(api_keys_edited_record, "to_dict")
            else vars(api_keys_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"api_keys_edited_record": api_keys_edited_record},
    }
    return res


async def delete_api_keys_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ApiKeys)
    query = query.filter(and_(models.ApiKeys.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        api_keys_deleted = record_to_delete.to_dict()
    else:
        api_keys_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"api_keys_deleted": api_keys_deleted},
    }
    return res


async def get_proxy_rules(request: Request, db: Session):

    query = db.query(models.ProxyRules)

    proxy_rules_all = query.all()
    proxy_rules_all = (
        [new_data.to_dict() for new_data in proxy_rules_all]
        if proxy_rules_all
        else proxy_rules_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"proxy_rules_all": proxy_rules_all},
    }
    return res


async def get_proxy_rules_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ProxyRules)
    query = query.filter(and_(models.ProxyRules.id == id))

    proxy_rules_one = query.first()

    proxy_rules_one = (
        (
            proxy_rules_one.to_dict()
            if hasattr(proxy_rules_one, "to_dict")
            else vars(proxy_rules_one)
        )
        if proxy_rules_one
        else proxy_rules_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"proxy_rules_one": proxy_rules_one},
    }
    return res


async def post_proxy_rules(
    request: Request,
    db: Session,
    raw_data: schemas.PostProxyRules,
):
    target_id: Union[int, float] = raw_data.target_id
    path_pattern: str = raw_data.path_pattern
    limit_count: Union[int, float] = raw_data.limit_count
    window_sec: Union[int, float] = raw_data.window_sec
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "target_id": target_id,
        "window_sec": window_sec,
        "limit_count": limit_count,
        "path_pattern": path_pattern,
        "created_at_dt": created_at_dt,
    }
    new_proxy_rules = models.ProxyRules(**record_to_be_added)
    db.add(new_proxy_rules)
    db.commit()
    # db.refresh(new_proxy_rules)
    proxy_rules_inserted_record = new_proxy_rules.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"proxy_rules_inserted_record": proxy_rules_inserted_record},
    }
    return res


async def put_proxy_rules_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProxyRulesId,
):
    id: Union[int, float] = raw_data.id
    target_id: Union[int, float] = raw_data.target_id
    path_pattern: str = raw_data.path_pattern
    limit_count: Union[int, float] = raw_data.limit_count
    window_sec: Union[int, float] = raw_data.window_sec
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ProxyRules)
    query = query.filter(and_(models.ProxyRules.id == id))
    proxy_rules_edited_record = query.first()

    if proxy_rules_edited_record:
        for key, value in {
            "id": id,
            "target_id": target_id,
            "window_sec": window_sec,
            "limit_count": limit_count,
            "path_pattern": path_pattern,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(proxy_rules_edited_record, key, value)

        db.commit()

        # db.refresh(proxy_rules_edited_record)

        proxy_rules_edited_record = (
            proxy_rules_edited_record.to_dict()
            if hasattr(proxy_rules_edited_record, "to_dict")
            else vars(proxy_rules_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"proxy_rules_edited_record": proxy_rules_edited_record},
    }
    return res


async def delete_proxy_rules_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ProxyRules)
    query = query.filter(and_(models.ProxyRules.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        proxy_rules_deleted = record_to_delete.to_dict()
    else:
        proxy_rules_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"proxy_rules_deleted": proxy_rules_deleted},
    }
    return res


async def delete_proxy_targets_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ProxyTargets)
    query = query.filter(and_(models.ProxyTargets.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        proxy_targets_deleted = record_to_delete.to_dict()
    else:
        proxy_targets_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"proxy_targets_deleted": proxy_targets_deleted},
    }
    return res
