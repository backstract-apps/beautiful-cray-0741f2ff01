from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text as text_sql, Interval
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




class CricketMatches(Base):
    __tablename__ = "cricket_matches"

    id = Column(Integer, primary_key=True, autoincrement=True)
    team_a_id = Column(Integer, nullable=True)
    team_b_id = Column(Integer, nullable=True)
    winner_team_id = Column(Integer, nullable=True)
    match_format = Column(String, nullable=True)
    tournament_name = Column(String, nullable=True)
    venue_name = Column(String, nullable=True)
    match_date_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    team_a_score = Column(String, nullable=True)
    team_b_score = Column(String, nullable=True)
    result_status = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class CricketPredictions(Base):
    __tablename__ = "cricket_predictions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    team_a_id = Column(Integer, nullable=True)
    team_b_id = Column(Integer, nullable=True)
    predicted_winner_id = Column(Integer, nullable=True)
    match_format = Column(String, nullable=True)
    venue_name = Column(String, nullable=True)
    team_a_win_prob = Column(Float, nullable=True)
    team_b_win_prob = Column(Float, nullable=True)
    prediction_basis_json = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class CricketTeams(Base):
    __tablename__ = "cricket_teams"

    id = Column(Integer, primary_key=True, autoincrement=True)
    team_name = Column(String)
    country_code = Column(String, nullable=True)
    logo_url = Column(String, nullable=True)
    preferred_format = Column(String, nullable=True)
    home_tournament = Column(String, nullable=True)
    total_matches_played = Column(Integer, nullable=True)
    total_wins = Column(Integer, nullable=True)
    total_losses = Column(Integer, nullable=True)
    total_draws = Column(Integer, nullable=True)
    winning_percentage = Column(Float, nullable=True)
    recent_form_json = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String)
    password = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


