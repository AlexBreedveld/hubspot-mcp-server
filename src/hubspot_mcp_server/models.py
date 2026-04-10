"""Shared Pydantic models used across HubSpot MCP tool modules."""

from typing import Optional

from pydantic import BaseModel, Field


# ---------------------------------------------------------------------------
# Pagination
# ---------------------------------------------------------------------------


class PaginationParams(BaseModel):
    """Common pagination parameters for list endpoints."""

    limit: Optional[int] = Field(
        None,
        description=(
            "Maximum number of results to return "
            "(default varies by endpoint, max 100)"
        ),
    )
    after: Optional[str] = Field(
        None,
        description=(
            "Cursor token for pagination "
            "(from previous response's paging.next.after)"
        ),
    )


# ---------------------------------------------------------------------------
# CRM Search
# ---------------------------------------------------------------------------


class SearchFilter(BaseModel):
    """A single property filter used in CRM search requests."""

    propertyName: str = Field(..., description="The property name to filter on")
    operator: str = Field(
        ...,
        description=(
            "Filter operator: EQ, NEQ, LT, LTE, GT, GTE, HAS_PROPERTY, "
            "NOT_HAS_PROPERTY, CONTAINS_TOKEN, NOT_CONTAINS_TOKEN, IN, "
            "NOT_IN, BETWEEN"
        ),
    )
    value: Optional[str] = Field(
        None, description="Filter value (for single-value operators)"
    )
    values: Optional[list[str]] = Field(
        None, description="Filter values (for IN, NOT_IN operators)"
    )
    highValue: Optional[str] = Field(
        None, description="High value for BETWEEN operator"
    )


class SearchFilterGroup(BaseModel):
    """A group of filters combined with AND logic."""

    filters: list[SearchFilter] = Field(
        ...,
        description="List of filters in this group (AND logic within group)",
    )


class CRMSearchRequest(BaseModel):
    """Request body for the CRM search endpoint."""

    filterGroups: Optional[list[SearchFilterGroup]] = Field(
        None,
        description=(
            "Filter groups (OR logic between groups, AND within group)"
        ),
    )
    sorts: Optional[list[dict]] = Field(
        None,
        description=(
            'Sort order, e.g. '
            '[{"propertyName": "createdate", "direction": "DESCENDING"}]'
        ),
    )
    query: Optional[str] = Field(
        None, description="Full-text search query string"
    )
    properties: Optional[list[str]] = Field(
        None, description="List of property names to include in response"
    )
    limit: Optional[int] = Field(
        10, description="Number of results per page (max 200)"
    )
    after: Optional[int] = Field(None, description="Offset for pagination")


# ---------------------------------------------------------------------------
# CRM Batch Operations
# ---------------------------------------------------------------------------


class BatchReadInput(BaseModel):
    """Input for batch read operations."""

    inputs: list[dict] = Field(
        ...,
        description='List of objects with \'id\' field, e.g. [{"id": "123"}]',
    )
    properties: Optional[list[str]] = Field(
        None, description="Properties to include in response"
    )
    idProperty: Optional[str] = Field(
        None,
        description=(
            "The unique property to use as identifier (default: id)"
        ),
    )


class BatchCreateInput(BaseModel):
    """Input for batch create operations."""

    inputs: list[dict] = Field(
        ...,
        description=(
            "List of objects to create, each with 'properties' dict"
        ),
    )


class BatchUpdateInput(BaseModel):
    """Input for batch update operations."""

    inputs: list[dict] = Field(
        ...,
        description=(
            "List of objects to update, each with 'id' and 'properties' dict"
        ),
    )


class BatchArchiveInput(BaseModel):
    """Input for batch archive (delete) operations."""

    inputs: list[dict] = Field(
        ...,
        description='List of objects with \'id\' field to archive',
    )


class BatchUpsertInput(BaseModel):
    """Input for batch upsert (create or update) operations."""

    inputs: list[dict] = Field(
        ...,
        description=(
            "List of objects to create or update, each with 'id', "
            "'idProperty', and 'properties'"
        ),
    )


# ---------------------------------------------------------------------------
# Associations
# ---------------------------------------------------------------------------


class AssociationSpec(BaseModel):
    """Specification for an association between two CRM objects."""

    associationCategory: str = Field(
        ...,
        description="Association category: HUBSPOT_DEFINED or USER_DEFINED",
    )
    associationTypeId: int = Field(
        ..., description="The numeric association type ID"
    )


# ---------------------------------------------------------------------------
# Properties
# ---------------------------------------------------------------------------


class PropertyOption(BaseModel):
    """An option value for an enumeration property."""

    label: str = Field(..., description="Display label for the option")
    value: str = Field(..., description="Internal value of the option")
    description: Optional[str] = Field(
        None, description="Optional description"
    )
    displayOrder: Optional[int] = Field(
        None, description="Display order (lower = shown first)"
    )
    hidden: Optional[bool] = Field(
        None, description="Whether the option is hidden"
    )
