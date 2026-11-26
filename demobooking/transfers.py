"""Explicit transfers routes and models for static analysis."""
from datetime import date, datetime, timezone
from typing import Annotated, Literal
from fastapi import APIRouter, Body, Cookie, Header, HTTPException, Query
from pydantic import BaseModel, Field
from demobooking.shared import Contact, CardPayment, CashPayment, TreeNode

router = APIRouter()

class TransfersSearchRequest(BaseModel):
    """transfers search: explicit request contract."""
    reference: str = Field(
        'demo-001',
        description='Business reference',
    )
    name: str = Field(
        'Demo booking',
        description='Display name',
    )
    quantity: int = Field(
        1,
        description='Number of units',
    )
    amount: float = Field(
        100.0,
        description='Price in currency units',
    )
    currency: Literal['RUB', 'USD', 'EUR'] = Field(
        'RUB',
        description='ISO currency',
    )
    status: Literal['draft', 'confirmed', 'cancelled'] = Field(
        'draft',
        description='Booking status',
    )
    note: str | None = Field(
        None,
        description='Optional traveller note',
    )
    start_date: date = Field(
        date(2026, 12, 1),
        description='Service start date',
    )
    end_date: date = Field(
        date(2026, 12, 2),
        description='Service end date',
    )
    created_at: datetime = Field(
        datetime(2026, 11, 2, tzinfo=timezone.utc),
        description='Creation timestamp',
    )
    active: bool = Field(
        True,
        description='Whether the request is active',
    )
    adults: int = Field(
        2,
        description='Adult traveller count',
    )
    children: int = Field(
        0,
        description='Child traveller count',
    )
    nights: int = Field(
        1,
        description='Duration in nights',
    )
    discount: float = Field(
        0.0,
        description='Discount amount',
    )
    tax: float = Field(
        0.0,
        description='Tax amount',
    )
    locale: str = Field(
        'ru-RU',
        description='Customer locale',
    )
    timezone_name: str = Field(
        'Asia/Novosibirsk',
        description='Customer timezone',
    )
    channel: Literal['web', 'mobile', 'agent'] = Field(
        'web',
        description='Sales channel',
    )
    supplier_reference: str = Field(
        'supplier-001',
        description='Supplier reference',
    )
    cancellation_reason: str = Field(
        '',
        description='Cancellation explanation',
    )
    billing_reference: str = Field(
        'bill-001',
        description='Billing reference',
    )
    contact: Contact = Field(
        Contact(),
        description='Nested traveller contact',
    )
    payment: Annotated[CardPayment | CashPayment, Field(discriminator='kind')] = Field(
        CashPayment(),
        description='Discriminated payment method',
    )
    tags: list[str] = Field(
        [],
        description='Search labels',
    )
    itinerary: TreeNode | None = Field(
        None,
        description='Recursive itinerary',
    )

class TransfersSearchResponse(BaseModel):
    """transfers search: explicit response contract."""
    reference: str = Field(
        'demo-001',
        description='Business reference',
    )
    name: str = Field(
        'Demo booking',
        description='Display name',
    )
    quantity: int = Field(
        1,
        description='Number of units',
    )
    amount: float = Field(
        100.0,
        description='Price in currency units',
    )
    currency: Literal['RUB', 'USD', 'EUR'] = Field(
        'RUB',
        description='ISO currency',
    )
    status: Literal['draft', 'confirmed', 'cancelled'] = Field(
        'draft',
        description='Booking status',
    )
    note: str | None = Field(
        None,
        description='Optional traveller note',
    )
    start_date: date = Field(
        date(2026, 12, 1),
        description='Service start date',
    )
    end_date: date = Field(
        date(2026, 12, 2),
        description='Service end date',
    )
    created_at: datetime = Field(
        datetime(2026, 11, 2, tzinfo=timezone.utc),
        description='Creation timestamp',
    )
    active: bool = Field(
        True,
        description='Whether the request is active',
    )
    adults: int = Field(
        2,
        description='Adult traveller count',
    )
    children: int = Field(
        0,
        description='Child traveller count',
    )
    nights: int = Field(
        1,
        description='Duration in nights',
    )
    discount: float = Field(
        0.0,
        description='Discount amount',
    )
    tax: float = Field(
        0.0,
        description='Tax amount',
    )
    locale: str = Field(
        'ru-RU',
        description='Customer locale',
    )
    timezone_name: str = Field(
        'Asia/Novosibirsk',
        description='Customer timezone',
    )
    channel: Literal['web', 'mobile', 'agent'] = Field(
        'web',
        description='Sales channel',
    )
    supplier_reference: str = Field(
        'supplier-001',
        description='Supplier reference',
    )
    cancellation_reason: str = Field(
        '',
        description='Cancellation explanation',
    )
    billing_reference: str = Field(
        'bill-001',
        description='Billing reference',
    )
    contact: Contact = Field(
        Contact(),
        description='Nested traveller contact',
    )
    payment: Annotated[CardPayment | CashPayment, Field(discriminator='kind')] = Field(
        CashPayment(),
        description='Discriminated payment method',
    )
    tags: list[str] = Field(
        [],
        description='Search labels',
    )
    itinerary: TreeNode | None = Field(
        None,
        description='Recursive itinerary',
    )

@router.post('/api/v1/transfers/search', response_model=TransfersSearchResponse, status_code=200, tags=['transfers'])
def transfers_search(payload: TransfersSearchRequest | None = Body(None), limit: int = Query(20, ge=1, le=100), campaign: str = Query('demo')) -> TransfersSearchResponse:
    """DB-061: Параметры или media type тела отличаются."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return TransfersSearchResponse(**values)

class TransfersCreateRequest(BaseModel):
    """transfers create: explicit request contract."""
    reference: str = Field(
        'demo-001',
        description='Business reference',
    )
    name: str = Field(
        ...,
        description='Display name',
    )
    quantity: int = Field(
        1,
        description='Number of units',
    )
    amount: float = Field(
        100.0,
        description='Price in currency units',
    )
    currency: Literal['RUB', 'USD', 'EUR'] = Field(
        'RUB',
        description='ISO currency',
    )
    status: Literal['draft', 'confirmed', 'cancelled'] = Field(
        'draft',
        description='Booking status',
    )
    note: str | None = Field(
        None,
        description='Optional traveller note',
    )
    start_date: date = Field(
        date(2026, 12, 1),
        description='Service start date',
    )
    end_date: date = Field(
        date(2026, 12, 2),
        description='Service end date',
    )
    created_at: datetime = Field(
        datetime(2026, 11, 2, tzinfo=timezone.utc),
        description='Creation timestamp',
    )
    active: bool = Field(
        True,
        description='Whether the request is active',
    )
    adults: int = Field(
        2,
        description='Adult traveller count',
    )
    children: int = Field(
        0,
        description='Child traveller count',
    )
    nights: int = Field(
        1,
        description='Duration in nights',
    )
    discount: float = Field(
        0.0,
        description='Discount amount',
    )
    tax: float = Field(
        0.0,
        description='Tax amount',
    )
    locale: str = Field(
        'ru-RU',
        description='Customer locale',
    )
    timezone_name: str = Field(
        'Asia/Novosibirsk',
        description='Customer timezone',
    )
    channel: Literal['web', 'mobile', 'agent'] = Field(
        'web',
        description='Sales channel',
    )
    supplier_reference: str = Field(
        'supplier-001',
        description='Supplier reference',
    )
    cancellation_reason: str = Field(
        '',
        description='Cancellation explanation',
    )
    billing_reference: str = Field(
        'bill-001',
        description='Billing reference',
    )
    contact: Contact = Field(
        Contact(),
        description='Nested traveller contact',
    )
    payment: Annotated[CardPayment | CashPayment, Field(discriminator='kind')] = Field(
        CashPayment(),
        description='Discriminated payment method',
    )
    tags: list[str] = Field(
        [],
        description='Search labels',
    )
    itinerary: TreeNode | None = Field(
        None,
        description='Recursive itinerary',
    )

class TransfersCreateResponse(BaseModel):
    """transfers create: explicit response contract."""
    reference: str = Field(
        'demo-001',
        description='Business reference',
    )
    name: str = Field(
        'Demo booking',
        description='Display name',
    )
    quantity: int = Field(
        1,
        description='Number of units',
    )
    amount: float = Field(
        100.0,
        description='Price in currency units',
    )
    currency: Literal['RUB', 'USD', 'EUR'] = Field(
        'RUB',
        description='ISO currency',
    )
    status: Literal['draft', 'confirmed', 'cancelled'] = Field(
        'draft',
        description='Booking status',
    )
    note: str | None = Field(
        None,
        description='Optional traveller note',
    )
    start_date: date = Field(
        date(2026, 12, 1),
        description='Service start date',
    )
    end_date: date = Field(
        date(2026, 12, 2),
        description='Service end date',
    )
    created_at: datetime = Field(
        datetime(2026, 11, 2, tzinfo=timezone.utc),
        description='Creation timestamp',
    )
    active: bool = Field(
        True,
        description='Whether the request is active',
    )
    adults: int = Field(
        2,
        description='Adult traveller count',
    )
    children: int = Field(
        0,
        description='Child traveller count',
    )
    nights: int = Field(
        1,
        description='Duration in nights',
    )
    discount: float = Field(
        0.0,
        description='Discount amount',
    )
    tax: float = Field(
        0.0,
        description='Tax amount',
    )
    locale: str = Field(
        'ru-RU',
        description='Customer locale',
    )
    timezone_name: str = Field(
        'Asia/Novosibirsk',
        description='Customer timezone',
    )
    channel: Literal['web', 'mobile', 'agent'] = Field(
        'web',
        description='Sales channel',
    )
    supplier_reference: str = Field(
        'supplier-001',
        description='Supplier reference',
    )
    cancellation_reason: str = Field(
        '',
        description='Cancellation explanation',
    )
    billing_reference: str = Field(
        'bill-001',
        description='Billing reference',
    )
    contact: Contact = Field(
        Contact(),
        description='Nested traveller contact',
    )
    payment: Annotated[CardPayment | CashPayment, Field(discriminator='kind')] = Field(
        CashPayment(),
        description='Discriminated payment method',
    )
    tags: list[str] = Field(
        [],
        description='Search labels',
    )
    itinerary: TreeNode | None = Field(
        None,
        description='Recursive itinerary',
    )

@router.post('/api/v1/transfers/create', response_model=TransfersCreateResponse, status_code=200, tags=['transfers'])
def transfers_create(payload: TransfersCreateRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> TransfersCreateResponse:
    """DB-062: Отличается обязательность."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return TransfersCreateResponse(**values)

class TransfersUpdateRequest(BaseModel):
    """transfers update: explicit request contract."""
    reference: str = Field(
        'demo-001',
        description='Business reference',
    )
    name: str = Field(
        'Demo booking',
        description='Display name',
    )
    quantity: int = Field(
        1,
        description='Number of units',
    )
    amount: float = Field(
        100.0,
        description='Price in currency units',
    )
    currency: Literal['RUB', 'USD', 'EUR'] = Field(
        'RUB',
        description='ISO currency',
    )
    status: Literal['draft', 'confirmed', 'cancelled'] = Field(
        'draft',
        description='Booking status',
    )
    note: str | None = Field(
        None,
        description='Optional traveller note',
    )
    start_date: date = Field(
        date(2026, 12, 1),
        description='Service start date',
    )
    end_date: date = Field(
        date(2026, 12, 2),
        description='Service end date',
    )
    created_at: datetime = Field(
        datetime(2026, 11, 2, tzinfo=timezone.utc),
        description='Creation timestamp',
    )
    active: bool = Field(
        True,
        description='Whether the request is active',
    )
    adults: int = Field(
        2,
        description='Adult traveller count',
    )
    children: int = Field(
        0,
        description='Child traveller count',
    )
    nights: int = Field(
        1,
        description='Duration in nights',
    )
    discount: float = Field(
        0.0,
        description='Discount amount',
    )
    tax: float = Field(
        0.0,
        description='Tax amount',
    )
    locale: str = Field(
        'ru-RU',
        description='Customer locale',
    )
    timezone_name: str = Field(
        'Asia/Novosibirsk',
        description='Customer timezone',
    )
    channel: Literal['web', 'mobile', 'agent'] = Field(
        'web',
        description='Sales channel',
    )
    supplier_reference: str = Field(
        'supplier-001',
        description='Supplier reference',
    )
    cancellation_reason: str = Field(
        '',
        description='Cancellation explanation',
    )
    billing_reference: str = Field(
        'bill-001',
        description='Billing reference',
    )
    contact: Contact = Field(
        Contact(),
        description='Nested traveller contact',
    )
    payment: Annotated[CardPayment | CashPayment, Field(discriminator='kind')] = Field(
        CashPayment(),
        description='Discriminated payment method',
    )
    tags: list[str] = Field(
        [],
        description='Search labels',
    )
    itinerary: TreeNode | None = Field(
        None,
        description='Recursive itinerary',
    )

class TransfersUpdateResponse(BaseModel):
    """transfers update: explicit response contract."""
    reference: str = Field(
        'demo-001',
        description='Business reference',
    )
    name: str = Field(
        'Demo booking',
        description='Display name',
    )
    quantity: int = Field(
        1,
        description='Number of units',
    )
    amount: float = Field(
        100.0,
        description='Price in currency units',
    )
    currency: Literal['RUB', 'USD', 'EUR'] = Field(
        'RUB',
        description='ISO currency',
    )
    status: Literal['draft', 'confirmed', 'cancelled'] = Field(
        'draft',
        description='Booking status',
    )
    note: str | None = Field(
        None,
        description='Optional traveller note',
    )
    start_date: date = Field(
        date(2026, 12, 1),
        description='Service start date',
    )
    end_date: date = Field(
        date(2026, 12, 2),
        description='Service end date',
    )
    created_at: datetime = Field(
        datetime(2026, 11, 2, tzinfo=timezone.utc),
        description='Creation timestamp',
    )
    active: bool = Field(
        True,
        description='Whether the request is active',
    )
    adults: int = Field(
        2,
        description='Adult traveller count',
    )
    children: int = Field(
        0,
        description='Child traveller count',
    )
    nights: int = Field(
        1,
        description='Duration in nights',
    )
    discount: float = Field(
        0.0,
        description='Discount amount',
    )
    tax: float = Field(
        0.0,
        description='Tax amount',
    )
    locale: str = Field(
        'ru-RU',
        description='Customer locale',
    )
    timezone_name: str = Field(
        'Asia/Novosibirsk',
        description='Customer timezone',
    )
    channel: Literal['web', 'mobile', 'agent'] = Field(
        'web',
        description='Sales channel',
    )
    supplier_reference: str = Field(
        'supplier-001',
        description='Supplier reference',
    )
    cancellation_reason: str = Field(
        '',
        description='Cancellation explanation',
    )
    billing_reference: str = Field(
        'bill-001',
        description='Billing reference',
    )
    contact: Contact = Field(
        Contact(),
        description='Nested traveller contact',
    )
    payment: Annotated[CardPayment | CashPayment, Field(discriminator='kind')] = Field(
        CashPayment(),
        description='Discriminated payment method',
    )
    tags: list[str] = Field(
        [],
        description='Search labels',
    )
    itinerary: TreeNode | None = Field(
        None,
        description='Recursive itinerary',
    )

@router.post('/api/v1/transfers/update', response_model=TransfersUpdateResponse, status_code=200, tags=['transfers'])
def transfers_update(payload: TransfersUpdateRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> TransfersUpdateResponse:
    """DB-063: Отличается допустимость null."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return TransfersUpdateResponse(**values)

class TransfersQuoteRequest(BaseModel):
    """transfers quote: explicit request contract."""
    reference: str = Field(
        'demo-001',
        description='Business reference',
    )
    name: str = Field(
        'Demo booking',
        description='Display name',
    )
    quantity: int = Field(
        1,
        description='Number of units',
    )
    amount: float = Field(
        100.0,
        description='Price in currency units',
    )
    currency: Literal['RUB', 'USD', 'EUR'] = Field(
        'RUB',
        description='ISO currency',
    )
    status: Literal['draft', 'confirmed', 'cancelled'] = Field(
        'draft',
        description='Booking status',
    )
    note: str | None = Field(
        None,
        description='Optional traveller note',
    )
    start_date: date = Field(
        date(2026, 12, 1),
        description='Service start date',
    )
    end_date: date = Field(
        date(2026, 12, 2),
        description='Service end date',
    )
    created_at: datetime = Field(
        datetime(2026, 11, 2, tzinfo=timezone.utc),
        description='Creation timestamp',
    )
    active: bool = Field(
        True,
        description='Whether the request is active',
    )
    adults: int = Field(
        2,
        description='Adult traveller count',
    )
    children: int = Field(
        0,
        description='Child traveller count',
    )
    nights: int = Field(
        1,
        description='Duration in nights',
    )
    discount: float = Field(
        0.0,
        description='Discount amount',
    )
    tax: float = Field(
        0.0,
        description='Tax amount',
    )
    locale: str = Field(
        'ru-RU',
        description='Customer locale',
    )
    timezone_name: str = Field(
        'Asia/Novosibirsk',
        description='Customer timezone',
    )
    channel: Literal['web', 'mobile', 'agent'] = Field(
        'web',
        description='Sales channel',
    )
    supplier_reference: str = Field(
        'supplier-001',
        description='Supplier reference',
    )
    cancellation_reason: str = Field(
        '',
        description='Cancellation explanation',
    )
    billing_reference: str = Field(
        'bill-001',
        description='Billing reference',
    )
    contact: Contact = Field(
        Contact(),
        description='Nested traveller contact',
    )
    payment: Annotated[CardPayment | CashPayment, Field(discriminator='kind')] = Field(
        CashPayment(),
        description='Discriminated payment method',
    )
    tags: list[str] = Field(
        [],
        description='Search labels',
    )
    itinerary: TreeNode | None = Field(
        None,
        description='Recursive itinerary',
    )

class TransfersQuoteResponse(BaseModel):
    """transfers quote: explicit response contract."""
    reference: str = Field(
        'demo-001',
        description='Business reference',
    )
    name: str = Field(
        'Demo booking',
        description='Display name',
    )
    quantity: int = Field(
        1,
        description='Number of units',
    )
    amount: float = Field(
        100.0,
        description='Price in currency units',
    )
    currency: Literal['RUB', 'USD', 'EUR'] = Field(
        'RUB',
        description='ISO currency',
    )
    status: Literal['draft', 'confirmed', 'cancelled'] = Field(
        'draft',
        description='Booking status',
    )
    note: str | None = Field(
        None,
        description='Optional traveller note',
    )
    start_date: date = Field(
        date(2026, 12, 1),
        description='Service start date',
    )
    end_date: date = Field(
        date(2026, 12, 2),
        description='Service end date',
    )
    created_at: datetime = Field(
        datetime(2026, 11, 2, tzinfo=timezone.utc),
        description='Creation timestamp',
    )
    active: bool = Field(
        True,
        description='Whether the request is active',
    )
    adults: int = Field(
        2,
        description='Adult traveller count',
    )
    children: int = Field(
        0,
        description='Child traveller count',
    )
    nights: int = Field(
        1,
        description='Duration in nights',
    )
    discount: float = Field(
        0.0,
        description='Discount amount',
    )
    tax: float = Field(
        0.0,
        description='Tax amount',
    )
    locale: str = Field(
        'ru-RU',
        description='Customer locale',
    )
    timezone_name: str = Field(
        'Asia/Novosibirsk',
        description='Customer timezone',
    )
    channel: Literal['web', 'mobile', 'agent'] = Field(
        'web',
        description='Sales channel',
    )
    supplier_reference: str = Field(
        'supplier-001',
        description='Supplier reference',
    )
    cancellation_reason: str = Field(
        '',
        description='Cancellation explanation',
    )
    billing_reference: str = Field(
        'bill-001',
        description='Billing reference',
    )
    contact: Contact = Field(
        Contact(),
        description='Nested traveller contact',
    )
    payment: Annotated[CardPayment | CashPayment, Field(discriminator='kind')] = Field(
        CashPayment(),
        description='Discriminated payment method',
    )
    tags: list[str] = Field(
        [],
        description='Search labels',
    )
    itinerary: TreeNode | None = Field(
        None,
        description='Recursive itinerary',
    )

@router.post('/api/v1/transfers/quote', response_model=TransfersQuoteResponse, status_code=200, tags=['transfers'])
def transfers_quote(payload: TransfersQuoteRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> TransfersQuoteResponse:
    """DB-064: Отличается тип, формат или enum."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return TransfersQuoteResponse(**values)

class TransfersConfirmRequest(BaseModel):
    """transfers confirm: explicit request contract."""
    reference: str = Field(
        'demo-001',
        description='Business reference',
    )
    name: str = Field(
        'Demo booking',
        description='Display name',
    )
    quantity: int = Field(
        1,
        description='Number of units',
    )
    amount: float = Field(
        100.0,
        description='Price in currency units',
    )
    currency: Literal['RUB', 'USD', 'EUR'] = Field(
        'RUB',
        description='ISO currency',
    )
    status: Literal['draft', 'confirmed', 'cancelled'] = Field(
        'draft',
        description='Booking status',
    )
    note: str | None = Field(
        None,
        description='Optional traveller note',
    )
    start_date: date = Field(
        date(2026, 12, 1),
        description='Service start date',
    )
    end_date: date = Field(
        date(2026, 12, 2),
        description='Service end date',
    )
    created_at: datetime = Field(
        datetime(2026, 11, 2, tzinfo=timezone.utc),
        description='Creation timestamp',
    )
    active: bool = Field(
        True,
        description='Whether the request is active',
    )
    adults: int = Field(
        2,
        description='Adult traveller count',
    )
    children: int = Field(
        0,
        description='Child traveller count',
    )
    nights: int = Field(
        1,
        description='Duration in nights',
    )
    discount: float = Field(
        0.0,
        description='Discount amount',
    )
    tax: float = Field(
        0.0,
        description='Tax amount',
    )
    locale: str = Field(
        'ru-RU',
        description='Customer locale',
    )
    timezone_name: str = Field(
        'Asia/Novosibirsk',
        description='Customer timezone',
    )
    channel: Literal['web', 'mobile', 'agent'] = Field(
        'web',
        description='Sales channel',
    )
    supplier_reference: str = Field(
        'supplier-001',
        description='Supplier reference',
    )
    cancellation_reason: str = Field(
        '',
        description='Cancellation explanation',
    )
    billing_reference: str = Field(
        'bill-001',
        description='Billing reference',
    )
    contact: Contact = Field(
        Contact(),
        description='Nested traveller contact',
    )
    payment: Annotated[CardPayment | CashPayment, Field(discriminator='kind')] = Field(
        CashPayment(),
        description='Discriminated payment method',
    )
    tags: list[str] = Field(
        [],
        description='Search labels',
    )
    itinerary: TreeNode | None = Field(
        None,
        description='Recursive itinerary',
    )

class TransfersConfirmResponse(BaseModel):
    """transfers confirm: explicit response contract."""
    reference: str = Field(
        'demo-001',
        description='Business reference',
    )
    name: str = Field(
        'Demo booking',
        description='Display name',
    )
    quantity: int = Field(
        1,
        description='Number of units',
    )
    amount: float = Field(
        100.0,
        description='Price in currency units',
    )
    currency: Literal['RUB', 'USD', 'EUR'] = Field(
        'RUB',
        description='ISO currency',
    )
    status: Literal['draft', 'confirmed', 'cancelled'] = Field(
        'draft',
        description='Booking status',
    )
    note: str | None = Field(
        None,
        description='Optional traveller note',
    )
    start_date: date = Field(
        date(2026, 12, 1),
        description='Service start date',
    )
    end_date: date = Field(
        date(2026, 12, 2),
        description='Service end date',
    )
    created_at: datetime = Field(
        datetime(2026, 11, 2, tzinfo=timezone.utc),
        description='Creation timestamp',
    )
    active: bool = Field(
        True,
        description='Whether the request is active',
    )
    adults: int = Field(
        2,
        description='Adult traveller count',
    )
    children: int = Field(
        0,
        description='Child traveller count',
    )
    nights: int = Field(
        1,
        description='Duration in nights',
    )
    discount: float = Field(
        0.0,
        description='Discount amount',
    )
    tax: float = Field(
        0.0,
        description='Tax amount',
    )
    locale: str = Field(
        'ru-RU',
        description='Customer locale',
    )
    timezone_name: str = Field(
        'Asia/Novosibirsk',
        description='Customer timezone',
    )
    channel: Literal['web', 'mobile', 'agent'] = Field(
        'web',
        description='Sales channel',
    )
    supplier_reference: str = Field(
        'supplier-001',
        description='Supplier reference',
    )
    cancellation_reason: str = Field(
        '',
        description='Cancellation explanation',
    )
    billing_reference: str = Field(
        'bill-001',
        description='Billing reference',
    )
    contact: Contact = Field(
        Contact(),
        description='Nested traveller contact',
    )
    payment: Annotated[CardPayment | CashPayment, Field(discriminator='kind')] = Field(
        CashPayment(),
        description='Discriminated payment method',
    )
    tags: list[str] = Field(
        [],
        description='Search labels',
    )
    itinerary: TreeNode | None = Field(
        None,
        description='Recursive itinerary',
    )

@router.post('/api/v1/transfers/confirm', response_model=TransfersConfirmResponse, status_code=200, tags=['transfers'])
def transfers_confirm(payload: TransfersConfirmRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> TransfersConfirmResponse:
    """DB-065: В коде добавлено поле или тело."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return TransfersConfirmResponse(**values)

class TransfersCancelRequest(BaseModel):
    """transfers cancel: explicit request contract."""
    reference: str = Field(
        'demo-001',
        description='Business reference',
    )
    name: str = Field(
        'Demo booking',
        description='Display name',
    )
    quantity: int = Field(
        1,
        description='Number of units',
    )
    amount: float = Field(
        100.0,
        description='Price in currency units',
    )
    currency: Literal['RUB', 'USD', 'EUR'] = Field(
        'RUB',
        description='ISO currency',
    )
    status: Literal['draft', 'confirmed', 'cancelled'] = Field(
        'draft',
        description='Booking status',
    )
    note: str | None = Field(
        None,
        description='Optional traveller note',
    )
    start_date: date = Field(
        date(2026, 12, 1),
        description='Service start date',
    )
    end_date: date = Field(
        date(2026, 12, 2),
        description='Service end date',
    )
    created_at: datetime = Field(
        datetime(2026, 11, 2, tzinfo=timezone.utc),
        description='Creation timestamp',
    )
    active: bool = Field(
        True,
        description='Whether the request is active',
    )
    adults: int = Field(
        2,
        description='Adult traveller count',
    )
    children: int = Field(
        0,
        description='Child traveller count',
    )
    nights: int = Field(
        1,
        description='Duration in nights',
    )
    discount: float = Field(
        0.0,
        description='Discount amount',
    )
    tax: float = Field(
        0.0,
        description='Tax amount',
    )
    locale: str = Field(
        'ru-RU',
        description='Customer locale',
    )
    timezone_name: str = Field(
        'Asia/Novosibirsk',
        description='Customer timezone',
    )
    channel: Literal['web', 'mobile', 'agent'] = Field(
        'web',
        description='Sales channel',
    )
    supplier_reference: str = Field(
        'supplier-001',
        description='Supplier reference',
    )
    cancellation_reason: str = Field(
        '',
        description='Cancellation explanation',
    )
    billing_reference: str = Field(
        'bill-001',
        description='Billing reference',
    )
    contact: Contact = Field(
        Contact(),
        description='Nested traveller contact',
    )
    payment: Annotated[CardPayment | CashPayment, Field(discriminator='kind')] = Field(
        CashPayment(),
        description='Discriminated payment method',
    )
    tags: list[str] = Field(
        [],
        description='Search labels',
    )
    itinerary: TreeNode | None = Field(
        None,
        description='Recursive itinerary',
    )

class TransfersCancelResponse(BaseModel):
    """transfers cancel: explicit response contract."""
    reference: str = Field(
        'demo-001',
        description='Business reference',
    )
    name: str = Field(
        'Demo booking',
        description='Display name',
    )
    quantity: int = Field(
        1,
        description='Number of units',
    )
    amount: float = Field(
        100.0,
        description='Price in currency units',
    )
    currency: Literal['RUB', 'USD', 'EUR'] = Field(
        'RUB',
        description='ISO currency',
    )
    status: Literal['draft', 'confirmed', 'cancelled'] = Field(
        'draft',
        description='Booking status',
    )
    note: str | None = Field(
        None,
        description='Optional traveller note',
    )
    start_date: date = Field(
        date(2026, 12, 1),
        description='Service start date',
    )
    end_date: date = Field(
        date(2026, 12, 2),
        description='Service end date',
    )
    created_at: datetime = Field(
        datetime(2026, 11, 2, tzinfo=timezone.utc),
        description='Creation timestamp',
    )
    active: bool = Field(
        True,
        description='Whether the request is active',
    )
    adults: int = Field(
        2,
        description='Adult traveller count',
    )
    children: int = Field(
        0,
        description='Child traveller count',
    )
    nights: int = Field(
        1,
        description='Duration in nights',
    )
    discount: float = Field(
        0.0,
        description='Discount amount',
    )
    tax: float = Field(
        0.0,
        description='Tax amount',
    )
    locale: str = Field(
        'ru-RU',
        description='Customer locale',
    )
    timezone_name: str = Field(
        'Asia/Novosibirsk',
        description='Customer timezone',
    )
    channel: Literal['web', 'mobile', 'agent'] = Field(
        'web',
        description='Sales channel',
    )
    supplier_reference: str = Field(
        'supplier-001',
        description='Supplier reference',
    )
    cancellation_reason: str = Field(
        '',
        description='Cancellation explanation',
    )
    billing_reference: str = Field(
        'bill-001',
        description='Billing reference',
    )
    contact: Contact = Field(
        Contact(),
        description='Nested traveller contact',
    )
    payment: Annotated[CardPayment | CashPayment, Field(discriminator='kind')] = Field(
        CashPayment(),
        description='Discriminated payment method',
    )
    tags: list[str] = Field(
        [],
        description='Search labels',
    )
    itinerary: TreeNode | None = Field(
        None,
        description='Recursive itinerary',
    )

@router.post('/api/v1/transfers/cancel', response_model=TransfersCancelResponse, status_code=200, tags=['transfers'])
def transfers_cancel(payload: TransfersCancelRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> TransfersCancelResponse:
    """DB-066: В коде отсутствует поле или тело."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return TransfersCancelResponse(**values)

class TransfersAvailabilityRequest(BaseModel):
    """transfers availability: explicit request contract."""
    reference: str = Field(
        'demo-001',
        description='Business reference',
    )
    name: str = Field(
        'Demo booking',
        description='Display name',
    )
    quantity: int = Field(
        1,
        description='Number of units',
    )
    amount: float = Field(
        100.0,
        description='Price in currency units',
    )
    currency: Literal['RUB', 'USD', 'EUR'] = Field(
        'RUB',
        description='ISO currency',
    )
    status: Literal['draft', 'confirmed', 'cancelled'] = Field(
        'draft',
        description='Booking status',
    )
    note: str | None = Field(
        None,
        description='Optional traveller note',
    )
    start_date: date = Field(
        date(2026, 12, 1),
        description='Service start date',
    )
    end_date: date = Field(
        date(2026, 12, 2),
        description='Service end date',
    )
    created_at: datetime = Field(
        datetime(2026, 11, 2, tzinfo=timezone.utc),
        description='Creation timestamp',
    )
    active: bool = Field(
        True,
        description='Whether the request is active',
    )
    adults: int = Field(
        2,
        description='Adult traveller count',
    )
    children: int = Field(
        0,
        description='Child traveller count',
    )
    nights: int = Field(
        1,
        description='Duration in nights',
    )
    discount: float = Field(
        0.0,
        description='Discount amount',
    )
    tax: float = Field(
        0.0,
        description='Tax amount',
    )
    locale: str = Field(
        'ru-RU',
        description='Customer locale',
    )
    timezone_name: str = Field(
        'Asia/Novosibirsk',
        description='Customer timezone',
    )
    channel: Literal['web', 'mobile', 'agent'] = Field(
        'web',
        description='Sales channel',
    )
    supplier_reference: str = Field(
        'supplier-001',
        description='Supplier reference',
    )
    cancellation_reason: str = Field(
        '',
        description='Cancellation explanation',
    )
    billing_reference: str = Field(
        'bill-001',
        description='Billing reference',
    )
    contact: Contact = Field(
        Contact(),
        description='Nested traveller contact',
    )
    payment: Annotated[CardPayment | CashPayment, Field(discriminator='kind')] = Field(
        CashPayment(),
        description='Discriminated payment method',
    )
    tags: list[str] = Field(
        [],
        description='Search labels',
    )
    itinerary: TreeNode | None = Field(
        None,
        description='Recursive itinerary',
    )

class TransfersAvailabilityResponse(BaseModel):
    """transfers availability: explicit response contract."""
    reference: str = Field(
        'demo-001',
        description='Business reference',
    )
    name: str = Field(
        'Demo booking',
        description='Display name',
    )
    quantity: int = Field(
        1,
        description='Number of units',
    )
    amount: float = Field(
        100.0,
        description='Price in currency units',
    )
    currency: Literal['RUB', 'USD', 'EUR'] = Field(
        'RUB',
        description='ISO currency',
    )
    status: Literal['draft', 'confirmed', 'cancelled'] = Field(
        'draft',
        description='Booking status',
    )
    note: str | None = Field(
        None,
        description='Optional traveller note',
    )
    start_date: date = Field(
        date(2026, 12, 1),
        description='Service start date',
    )
    end_date: date = Field(
        date(2026, 12, 2),
        description='Service end date',
    )
    created_at: datetime = Field(
        datetime(2026, 11, 2, tzinfo=timezone.utc),
        description='Creation timestamp',
    )
    active: bool = Field(
        True,
        description='Whether the request is active',
    )
    adults: int = Field(
        2,
        description='Adult traveller count',
    )
    children: int = Field(
        0,
        description='Child traveller count',
    )
    nights: int = Field(
        1,
        description='Duration in nights',
    )
    discount: float = Field(
        0.0,
        description='Discount amount',
    )
    tax: float = Field(
        0.0,
        description='Tax amount',
    )
    locale: str = Field(
        'ru-RU',
        description='Customer locale',
    )
    timezone_name: str = Field(
        'Asia/Novosibirsk',
        description='Customer timezone',
    )
    channel: Literal['web', 'mobile', 'agent'] = Field(
        'web',
        description='Sales channel',
    )
    supplier_reference: str = Field(
        'supplier-001',
        description='Supplier reference',
    )
    cancellation_reason: str = Field(
        '',
        description='Cancellation explanation',
    )
    billing_reference: str = Field(
        'bill-001',
        description='Billing reference',
    )
    contact: Contact = Field(
        Contact(),
        description='Nested traveller contact',
    )
    payment: Annotated[CardPayment | CashPayment, Field(discriminator='kind')] = Field(
        CashPayment(),
        description='Discriminated payment method',
    )
    tags: list[str] = Field(
        [],
        description='Search labels',
    )
    itinerary: TreeNode | None = Field(
        None,
        description='Recursive itinerary',
    )

@router.post('/api/v1/transfers/availability', response_model=TransfersAvailabilityResponse, status_code=201, tags=['transfers'])
def transfers_availability(payload: TransfersAvailabilityRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> TransfersAvailabilityResponse:
    """DB-067: Отличаются коды ответа."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return TransfersAvailabilityResponse(**values)

class TransfersPreviewRequest(BaseModel):
    """transfers preview: explicit request contract."""
    reference: str = Field(
        'demo-001',
        description='Business reference',
    )
    name: str = Field(
        'Demo booking',
        description='Display name',
    )
    quantity: int = Field(
        1,
        description='Number of units',
    )
    amount: float = Field(
        100.0,
        description='Price in currency units',
    )
    currency: Literal['RUB', 'USD', 'EUR'] = Field(
        'RUB',
        description='ISO currency',
    )
    status: Literal['draft', 'confirmed', 'cancelled'] = Field(
        'draft',
        description='Booking status',
    )
    note: str | None = Field(
        None,
        description='Optional traveller note',
    )
    start_date: date = Field(
        date(2026, 12, 1),
        description='Service start date',
    )
    end_date: date = Field(
        date(2026, 12, 2),
        description='Service end date',
    )
    created_at: datetime = Field(
        datetime(2026, 11, 2, tzinfo=timezone.utc),
        description='Creation timestamp',
    )
    active: bool = Field(
        True,
        description='Whether the request is active',
    )
    adults: int = Field(
        2,
        description='Adult traveller count',
    )
    children: int = Field(
        0,
        description='Child traveller count',
    )
    nights: int = Field(
        1,
        description='Duration in nights',
    )
    discount: float = Field(
        0.0,
        description='Discount amount',
    )
    tax: float = Field(
        0.0,
        description='Tax amount',
    )
    locale: str = Field(
        'ru-RU',
        description='Customer locale',
    )
    timezone_name: str = Field(
        'Asia/Novosibirsk',
        description='Customer timezone',
    )
    channel: Literal['web', 'mobile', 'agent'] = Field(
        'web',
        description='Sales channel',
    )
    supplier_reference: str = Field(
        'supplier-001',
        description='Supplier reference',
    )
    cancellation_reason: str = Field(
        '',
        description='Cancellation explanation',
    )
    billing_reference: str = Field(
        'bill-001',
        description='Billing reference',
    )
    contact: Contact = Field(
        Contact(),
        description='Nested traveller contact',
    )
    payment: Annotated[CardPayment | CashPayment, Field(discriminator='kind')] = Field(
        CashPayment(),
        description='Discriminated payment method',
    )
    tags: list[str] = Field(
        [],
        description='Search labels',
    )
    itinerary: TreeNode | None = Field(
        None,
        description='Recursive itinerary',
    )

class TransfersPreviewResponse(BaseModel):
    """transfers preview: explicit response contract."""
    reference: str = Field(
        'demo-001',
        description='Business reference',
    )
    name: str = Field(
        'Demo booking',
        description='Display name',
    )
    quantity: int = Field(
        1,
        description='Number of units',
    )
    amount: float = Field(
        100.0,
        description='Price in currency units',
    )
    currency: Literal['RUB', 'USD', 'EUR'] = Field(
        'RUB',
        description='ISO currency',
    )
    status: Literal['draft', 'confirmed', 'cancelled'] = Field(
        'draft',
        description='Booking status',
    )
    note: str | None = Field(
        None,
        description='Optional traveller note',
    )
    start_date: date = Field(
        date(2026, 12, 1),
        description='Service start date',
    )
    end_date: date = Field(
        date(2026, 12, 2),
        description='Service end date',
    )
    created_at: datetime = Field(
        datetime(2026, 11, 2, tzinfo=timezone.utc),
        description='Creation timestamp',
    )
    active: bool = Field(
        True,
        description='Whether the request is active',
    )
    adults: int = Field(
        2,
        description='Adult traveller count',
    )
    children: int = Field(
        0,
        description='Child traveller count',
    )
    nights: int = Field(
        1,
        description='Duration in nights',
    )
    discount: float = Field(
        0.0,
        description='Discount amount',
    )
    tax: float = Field(
        0.0,
        description='Tax amount',
    )
    locale: str = Field(
        'ru-RU',
        description='Customer locale',
    )
    timezone_name: str = Field(
        'Asia/Novosibirsk',
        description='Customer timezone',
    )
    channel: Literal['web', 'mobile', 'agent'] = Field(
        'web',
        description='Sales channel',
    )
    supplier_reference: str = Field(
        'supplier-001',
        description='Supplier reference',
    )
    cancellation_reason: str = Field(
        '',
        description='Cancellation explanation',
    )
    billing_reference: str = Field(
        'bill-001',
        description='Billing reference',
    )
    contact: Contact = Field(
        Contact(),
        description='Nested traveller contact',
    )
    payment: Annotated[CardPayment | CashPayment, Field(discriminator='kind')] = Field(
        CashPayment(),
        description='Discriminated payment method',
    )
    tags: list[str] = Field(
        [],
        description='Search labels',
    )
    itinerary: TreeNode | None = Field(
        None,
        description='Recursive itinerary',
    )

@router.post('/api/v1/transfers/preview', response_model=TransfersPreviewResponse, status_code=200, tags=['transfers'])
def transfers_preview(payload: TransfersPreviewRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> TransfersPreviewResponse:
    """DB-068: Несколько изменений во вложенных схемах."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return TransfersPreviewResponse(**values)

class TransfersValidateRequest(BaseModel):
    """transfers validate: explicit request contract."""
    reference: str = Field(
        'demo-001',
        description='Business reference',
    )
    name: str = Field(
        'Demo booking',
        description='Display name',
    )
    quantity: int = Field(
        1,
        description='Number of units',
    )
    amount: float = Field(
        100.0,
        description='Price in currency units',
    )
    currency: Literal['RUB', 'USD', 'EUR'] = Field(
        'RUB',
        description='ISO currency',
    )
    status: Literal['draft', 'confirmed', 'cancelled'] = Field(
        'draft',
        description='Booking status',
    )
    note: str | None = Field(
        None,
        description='Optional traveller note',
    )
    start_date: date = Field(
        date(2026, 12, 1),
        description='Service start date',
    )
    end_date: date = Field(
        date(2026, 12, 2),
        description='Service end date',
    )
    created_at: datetime = Field(
        datetime(2026, 11, 2, tzinfo=timezone.utc),
        description='Creation timestamp',
    )
    active: bool = Field(
        True,
        description='Whether the request is active',
    )
    adults: int = Field(
        2,
        description='Adult traveller count',
    )
    children: int = Field(
        0,
        description='Child traveller count',
    )
    nights: int = Field(
        1,
        description='Duration in nights',
    )
    discount: float = Field(
        0.0,
        description='Discount amount',
    )
    tax: float = Field(
        0.0,
        description='Tax amount',
    )
    locale: str = Field(
        'ru-RU',
        description='Customer locale',
    )
    timezone_name: str = Field(
        'Asia/Novosibirsk',
        description='Customer timezone',
    )
    channel: Literal['web', 'mobile', 'agent'] = Field(
        'web',
        description='Sales channel',
    )
    supplier_reference: str = Field(
        'supplier-001',
        description='Supplier reference',
    )
    cancellation_reason: str = Field(
        '',
        description='Cancellation explanation',
    )
    billing_reference: str = Field(
        'bill-001',
        description='Billing reference',
    )
    contact: Contact = Field(
        Contact(),
        description='Nested traveller contact',
    )
    payment: Annotated[CardPayment | CashPayment, Field(discriminator='kind')] = Field(
        CashPayment(),
        description='Discriminated payment method',
    )
    tags: list[str] = Field(
        [],
        description='Search labels',
    )
    itinerary: TreeNode | None = Field(
        None,
        description='Recursive itinerary',
    )

class TransfersValidateResponse(BaseModel):
    """transfers validate: explicit response contract."""
    reference: str = Field(
        'demo-001',
        description='Business reference',
    )
    name: str = Field(
        'Demo booking',
        description='Display name',
    )
    quantity: int = Field(
        1,
        description='Number of units',
    )
    amount: float = Field(
        100.0,
        description='Price in currency units',
    )
    currency: Literal['RUB', 'USD', 'EUR'] = Field(
        'RUB',
        description='ISO currency',
    )
    status: Literal['draft', 'confirmed', 'cancelled'] = Field(
        'draft',
        description='Booking status',
    )
    note: str | None = Field(
        None,
        description='Optional traveller note',
    )
    start_date: date = Field(
        date(2026, 12, 1),
        description='Service start date',
    )
    end_date: date = Field(
        date(2026, 12, 2),
        description='Service end date',
    )
    created_at: datetime = Field(
        datetime(2026, 11, 2, tzinfo=timezone.utc),
        description='Creation timestamp',
    )
    active: bool = Field(
        True,
        description='Whether the request is active',
    )
    adults: int = Field(
        2,
        description='Adult traveller count',
    )
    children: int = Field(
        0,
        description='Child traveller count',
    )
    nights: int = Field(
        1,
        description='Duration in nights',
    )
    discount: float = Field(
        0.0,
        description='Discount amount',
    )
    tax: float = Field(
        0.0,
        description='Tax amount',
    )
    locale: str = Field(
        'ru-RU',
        description='Customer locale',
    )
    timezone_name: str = Field(
        'Asia/Novosibirsk',
        description='Customer timezone',
    )
    channel: Literal['web', 'mobile', 'agent'] = Field(
        'web',
        description='Sales channel',
    )
    supplier_reference: str = Field(
        'supplier-001',
        description='Supplier reference',
    )
    cancellation_reason: str = Field(
        '',
        description='Cancellation explanation',
    )
    billing_reference: str = Field(
        'bill-001',
        description='Billing reference',
    )
    contact: Contact = Field(
        Contact(),
        description='Nested traveller contact',
    )
    payment: Annotated[CardPayment | CashPayment, Field(discriminator='kind')] = Field(
        CashPayment(),
        description='Discriminated payment method',
    )
    tags: list[str] = Field(
        [],
        description='Search labels',
    )
    itinerary: TreeNode | None = Field(
        None,
        description='Recursive itinerary',
    )

@router.post('/api/v1/transfers/validate', response_model=TransfersValidateResponse, status_code=200, tags=['transfers'])
def transfers_validate(payload: TransfersValidateRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> TransfersValidateResponse:
    """DB-069: Контрольное совпадение."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return TransfersValidateResponse(**values)

class TransfersInternalReconcileRequest(BaseModel):
    """transfers internal-reconcile: explicit request contract."""
    reference: str = Field(
        'demo-001',
        description='Business reference',
    )
    name: str = Field(
        'Demo booking',
        description='Display name',
    )
    quantity: int = Field(
        1,
        description='Number of units',
    )
    amount: float = Field(
        100.0,
        description='Price in currency units',
    )
    currency: Literal['RUB', 'USD', 'EUR'] = Field(
        'RUB',
        description='ISO currency',
    )
    status: Literal['draft', 'confirmed', 'cancelled'] = Field(
        'draft',
        description='Booking status',
    )
    note: str | None = Field(
        None,
        description='Optional traveller note',
    )
    start_date: date = Field(
        date(2026, 12, 1),
        description='Service start date',
    )
    end_date: date = Field(
        date(2026, 12, 2),
        description='Service end date',
    )
    created_at: datetime = Field(
        datetime(2026, 11, 2, tzinfo=timezone.utc),
        description='Creation timestamp',
    )
    active: bool = Field(
        True,
        description='Whether the request is active',
    )
    adults: int = Field(
        2,
        description='Adult traveller count',
    )
    children: int = Field(
        0,
        description='Child traveller count',
    )
    nights: int = Field(
        1,
        description='Duration in nights',
    )
    discount: float = Field(
        0.0,
        description='Discount amount',
    )
    tax: float = Field(
        0.0,
        description='Tax amount',
    )
    locale: str = Field(
        'ru-RU',
        description='Customer locale',
    )
    timezone_name: str = Field(
        'Asia/Novosibirsk',
        description='Customer timezone',
    )
    channel: Literal['web', 'mobile', 'agent'] = Field(
        'web',
        description='Sales channel',
    )
    supplier_reference: str = Field(
        'supplier-001',
        description='Supplier reference',
    )
    cancellation_reason: str = Field(
        '',
        description='Cancellation explanation',
    )
    billing_reference: str = Field(
        'bill-001',
        description='Billing reference',
    )
    contact: Contact = Field(
        Contact(),
        description='Nested traveller contact',
    )
    payment: Annotated[CardPayment | CashPayment, Field(discriminator='kind')] = Field(
        CashPayment(),
        description='Discriminated payment method',
    )
    tags: list[str] = Field(
        [],
        description='Search labels',
    )
    itinerary: TreeNode | None = Field(
        None,
        description='Recursive itinerary',
    )

class TransfersInternalReconcileResponse(BaseModel):
    """transfers internal-reconcile: explicit response contract."""
    reference: str = Field(
        'demo-001',
        description='Business reference',
    )
    name: str = Field(
        'Demo booking',
        description='Display name',
    )
    quantity: int = Field(
        1,
        description='Number of units',
    )
    amount: float = Field(
        100.0,
        description='Price in currency units',
    )
    currency: Literal['RUB', 'USD', 'EUR'] = Field(
        'RUB',
        description='ISO currency',
    )
    status: Literal['draft', 'confirmed', 'cancelled'] = Field(
        'draft',
        description='Booking status',
    )
    note: str | None = Field(
        None,
        description='Optional traveller note',
    )
    start_date: date = Field(
        date(2026, 12, 1),
        description='Service start date',
    )
    end_date: date = Field(
        date(2026, 12, 2),
        description='Service end date',
    )
    created_at: datetime = Field(
        datetime(2026, 11, 2, tzinfo=timezone.utc),
        description='Creation timestamp',
    )
    active: bool = Field(
        True,
        description='Whether the request is active',
    )
    adults: int = Field(
        2,
        description='Adult traveller count',
    )
    children: int = Field(
        0,
        description='Child traveller count',
    )
    nights: int = Field(
        1,
        description='Duration in nights',
    )
    discount: float = Field(
        0.0,
        description='Discount amount',
    )
    tax: float = Field(
        0.0,
        description='Tax amount',
    )
    locale: str = Field(
        'ru-RU',
        description='Customer locale',
    )
    timezone_name: str = Field(
        'Asia/Novosibirsk',
        description='Customer timezone',
    )
    channel: Literal['web', 'mobile', 'agent'] = Field(
        'web',
        description='Sales channel',
    )
    supplier_reference: str = Field(
        'supplier-001',
        description='Supplier reference',
    )
    cancellation_reason: str = Field(
        '',
        description='Cancellation explanation',
    )
    billing_reference: str = Field(
        'bill-001',
        description='Billing reference',
    )
    contact: Contact = Field(
        Contact(),
        description='Nested traveller contact',
    )
    payment: Annotated[CardPayment | CashPayment, Field(discriminator='kind')] = Field(
        CashPayment(),
        description='Discriminated payment method',
    )
    tags: list[str] = Field(
        [],
        description='Search labels',
    )
    itinerary: TreeNode | None = Field(
        None,
        description='Recursive itinerary',
    )

@router.post('/api/v1/transfers/internal-reconcile', response_model=TransfersInternalReconcileResponse, status_code=200, tags=['transfers'])
def transfers_internal_reconcile(payload: TransfersInternalReconcileRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> TransfersInternalReconcileResponse:
    """DB-070: Операция есть только в коде."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return TransfersInternalReconcileResponse(**values)

