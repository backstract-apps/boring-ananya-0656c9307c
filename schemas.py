from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ApiKeys(BaseModel):
    user_id: Optional[Union[int, float]]=None
    key_hash: Optional[str]=None
    label: Optional[str]=None
    is_revoked: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadApiKeys(BaseModel):
    user_id: Optional[Union[int, float]]=None
    key_hash: Optional[str]=None
    label: Optional[str]=None
    is_revoked: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ProxyTargets(BaseModel):
    base_url: Optional[str]=None
    health_path: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadProxyTargets(BaseModel):
    base_url: Optional[str]=None
    health_path: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ProxyRules(BaseModel):
    target_id: Optional[Union[int, float]]=None
    path_pattern: Optional[str]=None
    limit_count: Optional[Union[int, float]]=None
    window_sec: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadProxyRules(BaseModel):
    target_id: Optional[Union[int, float]]=None
    path_pattern: Optional[str]=None
    limit_count: Optional[Union[int, float]]=None
    window_sec: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class TrafficLogs(BaseModel):
    rule_id: Optional[Union[int, float]]=None
    api_key_id: Optional[Union[int, float]]=None
    status_code: Optional[Union[int, float]]=None
    latency_ms: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadTrafficLogs(BaseModel):
    rule_id: Optional[Union[int, float]]=None
    api_key_id: Optional[Union[int, float]]=None
    status_code: Optional[Union[int, float]]=None
    latency_ms: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTrafficLogs(BaseModel):
    rule_id: Optional[Union[int, float]]=None
    api_key_id: Optional[Union[int, float]]=None
    status_code: Optional[Union[int, float]]=None
    latency_ms: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTrafficLogsId(BaseModel):
    id: Union[int, float] = Field(...)
    rule_id: Optional[Union[int, float]]=None
    api_key_id: Optional[Union[int, float]]=None
    status_code: Optional[Union[int, float]]=None
    latency_ms: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProxyTargets(BaseModel):
    base_url: Optional[str]=None
    health_path: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProxyTargetsId(BaseModel):
    id: Union[int, float] = Field(...)
    base_url: Optional[str]=None
    health_path: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostApiKeys(BaseModel):
    user_id: Optional[Union[int, float]]=None
    key_hash: Optional[str]=None
    label: Optional[str]=None
    is_revoked: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutApiKeysId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    key_hash: Optional[str]=None
    label: Optional[str]=None
    is_revoked: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProxyRules(BaseModel):
    target_id: Optional[Union[int, float]]=None
    path_pattern: Optional[str]=None
    limit_count: Optional[Union[int, float]]=None
    window_sec: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProxyRulesId(BaseModel):
    id: Union[int, float] = Field(...)
    target_id: Optional[Union[int, float]]=None
    path_pattern: Optional[str]=None
    limit_count: Optional[Union[int, float]]=None
    window_sec: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTrafficLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_traffic_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTrafficLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_traffic_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProxyTargetsIdQueryParams(BaseModel):
    """Query parameter validation for get_proxy_targets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetApiKeysIdQueryParams(BaseModel):
    """Query parameter validation for get_api_keys_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteApiKeysIdQueryParams(BaseModel):
    """Query parameter validation for delete_api_keys_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProxyRulesIdQueryParams(BaseModel):
    """Query parameter validation for get_proxy_rules_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProxyRulesIdQueryParams(BaseModel):
    """Query parameter validation for delete_proxy_rules_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProxyTargetsIdQueryParams(BaseModel):
    """Query parameter validation for delete_proxy_targets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
