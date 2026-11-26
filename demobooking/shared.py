"""Shared nested, discriminated and recursive fixture schemas."""
from __future__ import annotations
from typing import Literal
from pydantic import BaseModel, Field


class Contact(BaseModel):
    """Traveller contact; note allows null in the implementation."""
    name: str = 'Demo Guest'
    note: str | None = None


class CardPayment(BaseModel):
    """Synthetic card token; never a real card number."""
    kind: Literal['card'] = 'card'
    token: str = 'synthetic-token'
    installments: int = 1


class CashPayment(BaseModel):
    """Cash payment branch."""
    kind: Literal['cash'] = 'cash'
    receipt: str = 'synthetic-receipt'


class TreeNode(BaseModel):
    """Recursive itinerary; finite default prevents recursive construction."""
    name: str = 'journey'
    children: list[TreeNode] = Field(default_factory=list)
