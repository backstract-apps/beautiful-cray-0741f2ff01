from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class CricketMatches(BaseModel):
    team_a_id: Optional[Union[int, float]]=None
    team_b_id: Optional[Union[int, float]]=None
    winner_team_id: Optional[Union[int, float]]=None
    match_format: Optional[str]=None
    tournament_name: Optional[str]=None
    venue_name: Optional[str]=None
    match_date_dt: Optional[Any]=None
    team_a_score: Optional[str]=None
    team_b_score: Optional[str]=None
    result_status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadCricketMatches(BaseModel):
    team_a_id: Optional[Union[int, float]]=None
    team_b_id: Optional[Union[int, float]]=None
    winner_team_id: Optional[Union[int, float]]=None
    match_format: Optional[str]=None
    tournament_name: Optional[str]=None
    venue_name: Optional[str]=None
    match_date_dt: Optional[Any]=None
    team_a_score: Optional[str]=None
    team_b_score: Optional[str]=None
    result_status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class CricketPredictions(BaseModel):
    team_a_id: Optional[Union[int, float]]=None
    team_b_id: Optional[Union[int, float]]=None
    predicted_winner_id: Optional[Union[int, float]]=None
    match_format: Optional[str]=None
    venue_name: Optional[str]=None
    team_a_win_prob: Optional[float]=None
    team_b_win_prob: Optional[float]=None
    prediction_basis_json: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCricketPredictions(BaseModel):
    team_a_id: Optional[Union[int, float]]=None
    team_b_id: Optional[Union[int, float]]=None
    predicted_winner_id: Optional[Union[int, float]]=None
    match_format: Optional[str]=None
    venue_name: Optional[str]=None
    team_a_win_prob: Optional[float]=None
    team_b_win_prob: Optional[float]=None
    prediction_basis_json: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class CricketTeams(BaseModel):
    team_name: str
    country_code: Optional[str]=None
    logo_url: Optional[str]=None
    preferred_format: Optional[str]=None
    home_tournament: Optional[str]=None
    total_matches_played: Optional[Union[int, float]]=None
    total_wins: Optional[Union[int, float]]=None
    total_losses: Optional[Union[int, float]]=None
    total_draws: Optional[Union[int, float]]=None
    winning_percentage: Optional[float]=None
    recent_form_json: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadCricketTeams(BaseModel):
    team_name: str
    country_code: Optional[str]=None
    logo_url: Optional[str]=None
    preferred_format: Optional[str]=None
    home_tournament: Optional[str]=None
    total_matches_played: Optional[Union[int, float]]=None
    total_wins: Optional[Union[int, float]]=None
    total_losses: Optional[Union[int, float]]=None
    total_draws: Optional[Union[int, float]]=None
    winning_percentage: Optional[float]=None
    recent_form_json: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostCricketTeams(BaseModel):
    team_name: str = Field(..., max_length=255)
    country_code: Optional[str]=None
    logo_url: Optional[str]=None
    preferred_format: Optional[str]=None
    home_tournament: Optional[str]=None
    total_matches_played: Optional[Union[int, float]]=None
    total_wins: Optional[Union[int, float]]=None
    total_losses: Optional[Union[int, float]]=None
    total_draws: Optional[Union[int, float]]=None
    winning_percentage: Optional[Any]=None
    recent_form_json: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCricketTeamsId(BaseModel):
    id: str = Field(..., max_length=100)
    team_name: str = Field(..., max_length=255)
    country_code: Optional[str]=None
    logo_url: Optional[str]=None
    preferred_format: Optional[str]=None
    home_tournament: Optional[str]=None
    total_matches_played: Optional[Union[int, float]]=None
    total_wins: Optional[Union[int, float]]=None
    total_losses: Optional[Union[int, float]]=None
    total_draws: Optional[Union[int, float]]=None
    winning_percentage: Optional[Any]=None
    recent_form_json: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCricketMatches(BaseModel):
    team_a_id: Optional[Union[int, float]]=None
    team_b_id: Optional[Union[int, float]]=None
    winner_team_id: Optional[Union[int, float]]=None
    match_format: Optional[str]=None
    tournament_name: Optional[str]=None
    venue_name: Optional[str]=None
    match_date_dt: Optional[str]=None
    team_a_score: Optional[str]=None
    team_b_score: Optional[str]=None
    result_status: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCricketMatchesId(BaseModel):
    id: str = Field(..., max_length=100)
    team_a_id: Optional[Union[int, float]]=None
    team_b_id: Optional[Union[int, float]]=None
    winner_team_id: Optional[Union[int, float]]=None
    match_format: Optional[str]=None
    tournament_name: Optional[str]=None
    venue_name: Optional[str]=None
    match_date_dt: Optional[str]=None
    team_a_score: Optional[str]=None
    team_b_score: Optional[str]=None
    result_status: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostCricketPredictions(BaseModel):
    team_a_id: Optional[Union[int, float]]=None
    team_b_id: Optional[Union[int, float]]=None
    predicted_winner_id: Optional[Union[int, float]]=None
    match_format: Optional[str]=None
    venue_name: Optional[str]=None
    team_a_win_prob: Optional[Any]=None
    team_b_win_prob: Optional[Any]=None
    prediction_basis_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCricketPredictionsId(BaseModel):
    id: str = Field(..., max_length=100)
    team_a_id: Optional[Union[int, float]]=None
    team_b_id: Optional[Union[int, float]]=None
    predicted_winner_id: Optional[Union[int, float]]=None
    match_format: Optional[str]=None
    venue_name: Optional[str]=None
    team_a_win_prob: Optional[Any]=None
    team_b_win_prob: Optional[Any]=None
    prediction_basis_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetCricketTeamsIdQueryParams(BaseModel):
    """Query parameter validation for get_cricket_teams_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCricketTeamsIdQueryParams(BaseModel):
    """Query parameter validation for delete_cricket_teams_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCricketMatchesIdQueryParams(BaseModel):
    """Query parameter validation for get_cricket_matches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCricketMatchesIdQueryParams(BaseModel):
    """Query parameter validation for delete_cricket_matches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCricketPredictionsIdQueryParams(BaseModel):
    """Query parameter validation for get_cricket_predictions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCricketPredictionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_cricket_predictions_id"""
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
