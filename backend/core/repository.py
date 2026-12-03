"""
Base repository pattern for MongoDB collections.

Each domain model repository inherits from BaseRepository and provides
collection name, validation schema, and index definitions.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional
from datetime import datetime

from bson import ObjectId
from pymongo.collection import Collection
from pymongo.results import InsertOneResult, UpdateResult, DeleteResult

from core.database import get_collection


class BaseRepository:
    """Base repository for a MongoDB collection."""

    collection_name: str = ""
    indexes: List[Dict[str, Any]] = []  # list of index spec dicts

    def __init__(self) -> None:
        if not self.collection_name:
            raise ValueError("collection_name must be defined")
        self._collection: Collection = get_collection(self.collection_name)

    @property
    def collection(self) -> Collection:
        return self._collection

    def ensure_indexes(self) -> None:
        """Create indexes defined on the repository."""
        for index_spec in self.indexes:
            keys = index_spec.get("keys", [])
            options = index_spec.get("options", {})
            self.collection.create_index(keys, **options)

    # ------------------------------------------------------------------
    # CRUD
    # ------------------------------------------------------------------
    def insert_one(self, document: Dict[str, Any]) -> str:
        """Insert a document and return its string _id."""
        now = datetime.utcnow()
        document.setdefault("created_at", now)
        document.setdefault("updated_at", now)
        result: InsertOneResult = self.collection.insert_one(document)
        return str(result.inserted_id)

    def find_by_id(self, doc_id: str) -> Optional[Dict[str, Any]]:
        """Find a document by its string _id."""
        try:
            oid = ObjectId(doc_id)
        except Exception:
            return None
        doc = self.collection.find_one({"_id": oid})
        if doc:
            doc["id"] = str(doc.pop("_id"))
        return doc

    def find_one(self, filter: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Find a single document matching filter."""
        doc = self.collection.find_one(filter)
        if doc:
            doc["id"] = str(doc.pop("_id"))
        return doc

    def find_many(
        self,
        filter: Optional[Dict[str, Any]] = None,
        sort: Optional[List[tuple]] = None,
        skip: int = 0,
        limit: int = 50,
        projection: Optional[Dict[str, Any]] = None,
    ) -> List[Dict[str, Any]]:
        """Find many documents with optional sort, pagination, projection."""
        cursor = self.collection.find(filter or {}, projection or {})
        if sort:
            cursor = cursor.sort(sort)
        cursor = cursor.skip(skip).limit(limit)
        results = []
        for doc in cursor:
            doc["id"] = str(doc.pop("_id"))
            results.append(doc)
        return results

    def count(self, filter: Optional[Dict[str, Any]] = None) -> int:
        """Count documents matching filter."""
        return self.collection.count_documents(filter or {})

    def update_by_id(self, doc_id: str, updates: Dict[str, Any]) -> bool:
        """Update a document by string _id. Returns True if matched."""
        try:
            oid = ObjectId(doc_id)
        except Exception:
            return False
        updates["updated_at"] = datetime.utcnow()
        result: UpdateResult = self.collection.update_one(
            {"_id": oid}, {"$set": updates}
        )
        return result.matched_count > 0

    def delete_by_id(self, doc_id: str) -> bool:
        """Delete a document by string _id. Returns True if deleted."""
        try:
            oid = ObjectId(doc_id)
        except Exception:
            return False
        result: DeleteResult = self.collection.delete_one({"_id": oid})
        return result.deleted_count > 0

    def delete_many(self, filter: Dict[str, Any]) -> int:
        """Delete many documents matching filter. Returns deleted count."""
        result: DeleteResult = self.collection.delete_many(filter)
        return result.deleted_count

    def aggregate(self, pipeline: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Run an aggregation pipeline."""
        results = []
        for doc in self.collection.aggregate(pipeline):
            if "_id" in doc:
                doc["id"] = str(doc.pop("_id"))
            results.append(doc)
        return results
