"""
MongoDB connection manager using PyMongo.

Provides a singleton-style connection to MongoDB and helpers to get collections.
Designed to work with Django 6.1 where no official MongoDB backend exists.
"""

from __future__ import annotations

import os
from typing import Optional

from pymongo import MongoClient
from pymongo.database import Database
from pymongo.collection import Collection

_client: Optional[MongoClient] = None
_db: Optional[Database] = None


def get_client() -> MongoClient:
    """Return a shared MongoClient instance."""
    global _client
    if _client is None:
        uri = os.environ.get("MONGODB_URI", "mongodb://mongodb:27017/")
        _client = MongoClient(uri, serverSelectionTimeoutMS=5000)
    return _client


def get_database() -> Database:
    """Return the configured database."""
    global _db
    if _db is None:
        db_name = os.environ.get("MONGODB_DB_NAME", "healthcare_portal")
        _db = get_client()[db_name]
    return _db


def get_collection(name: str) -> Collection:
    """Return a collection by name."""
    return get_database()[name]


def close_client() -> None:
    """Close the MongoDB client (mainly for testing)."""
    global _client, _db
    if _client is not None:
        _client.close()
        _client = None
        _db = None


def ping() -> bool:
    """Check if MongoDB is reachable. Returns True/False."""
    try:
        get_client().admin.command("ping")
        return True
    except Exception:
        return False
