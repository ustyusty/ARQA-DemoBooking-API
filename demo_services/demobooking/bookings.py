"""Explicit bookings routes and models for static analysis."""
from datetime import date, datetime, timezone
from typing import Annotated, Literal
from fastapi import APIRouter, Body, Cookie, Header, HTTPException, Query
from pydantic import BaseModel, Field
from demobooking.shared import Contact, CardPayment, CashPayment, TreeNode

router = APIRouter()

class BookingsSearchRequest(BaseModel):
    """bookings search: explicit request contract."""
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

class BookingsSearchResponse(BaseModel):
    """bookings search: explicit response contract."""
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

@router.post('/api/v1/bookings/search', response_model=BookingsSearchResponse, status_code=200, tags=['bookings'])
def bookings_search(payload: BookingsSearchRequest | None = Body(None), limit: int = Query(20, ge=1, le=100), campaign: str = Query('demo')) -> BookingsSearchResponse:
    """DB-001: Параметры или media type тела отличаются."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return BookingsSearchResponse(**values)

class BookingsCreateRequest(BaseModel):
    """bookings create: explicit request contract."""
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

class BookingsCreateResponse(BaseModel):
    """bookings create: explicit response contract."""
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

@router.post('/api/v1/bookings/create', response_model=BookingsCreateResponse, status_code=200, tags=['bookings'])
def bookings_create(payload: BookingsCreateRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> BookingsCreateResponse:
    """DB-002: Отличается обязательность."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return BookingsCreateResponse(**values)

class BookingsUpdateRequest(BaseModel):
    """bookings update: explicit request contract."""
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

class BookingsUpdateResponse(BaseModel):
    """bookings update: explicit response contract."""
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

@router.post('/api/v1/bookings/update', response_model=BookingsUpdateResponse, status_code=200, tags=['bookings'])
def bookings_update(payload: BookingsUpdateRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> BookingsUpdateResponse:
    """DB-003: Отличается допустимость null."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return BookingsUpdateResponse(**values)

class BookingsQuoteRequest(BaseModel):
    """bookings quote: explicit request contract."""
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

class BookingsQuoteResponse(BaseModel):
    """bookings quote: explicit response contract."""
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

@router.post('/api/v1/bookings/quote', response_model=BookingsQuoteResponse, status_code=200, tags=['bookings'])
def bookings_quote(payload: BookingsQuoteRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> BookingsQuoteResponse:
    """DB-004: Отличается тип, формат или enum."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return BookingsQuoteResponse(**values)

class BookingsConfirmRequest(BaseModel):
    """bookings confirm: explicit request contract."""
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

class BookingsConfirmResponse(BaseModel):
    """bookings confirm: explicit response contract."""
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

@router.post('/api/v1/bookings/confirm', response_model=BookingsConfirmResponse, status_code=200, tags=['bookings'])
def bookings_confirm(payload: BookingsConfirmRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> BookingsConfirmResponse:
    """DB-005: В коде добавлено поле или тело."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return BookingsConfirmResponse(**values)

class BookingsCancelRequest(BaseModel):
    """bookings cancel: explicit request contract."""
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

class BookingsCancelResponse(BaseModel):
    """bookings cancel: explicit response contract."""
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

@router.post('/api/v1/bookings/cancel', response_model=BookingsCancelResponse, status_code=200, tags=['bookings'])
def bookings_cancel(payload: BookingsCancelRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> BookingsCancelResponse:
    """DB-006: В коде отсутствует поле или тело."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return BookingsCancelResponse(**values)

class BookingsAvailabilityRequest(BaseModel):
    """bookings availability: explicit request contract."""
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

class BookingsAvailabilityResponse(BaseModel):
    """bookings availability: explicit response contract."""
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

@router.post('/api/v1/bookings/availability', response_model=BookingsAvailabilityResponse, status_code=201, tags=['bookings'])
def bookings_availability(payload: BookingsAvailabilityRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> BookingsAvailabilityResponse:
    """DB-007: Отличаются коды ответа."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return BookingsAvailabilityResponse(**values)

class BookingsPreviewRequest(BaseModel):
    """bookings preview: explicit request contract."""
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

class BookingsPreviewResponse(BaseModel):
    """bookings preview: explicit response contract."""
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

@router.post('/api/v1/bookings/preview', response_model=BookingsPreviewResponse, status_code=200, tags=['bookings'])
def bookings_preview(payload: BookingsPreviewRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> BookingsPreviewResponse:
    """DB-008: Несколько изменений во вложенных схемах."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return BookingsPreviewResponse(**values)

class BookingsValidateRequest(BaseModel):
    """bookings validate: explicit request contract."""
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

class BookingsValidateResponse(BaseModel):
    """bookings validate: explicit response contract."""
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

@router.post('/api/v1/bookings/validate', response_model=BookingsValidateResponse, status_code=200, tags=['bookings'])
def bookings_validate(payload: BookingsValidateRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> BookingsValidateResponse:
    """DB-009: Контрольное совпадение."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return BookingsValidateResponse(**values)

class BookingsInternalReconcileRequest(BaseModel):
    """bookings internal-reconcile: explicit request contract."""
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

class BookingsInternalReconcileResponse(BaseModel):
    """bookings internal-reconcile: explicit response contract."""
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

@router.post('/api/v1/bookings/internal-reconcile', response_model=BookingsInternalReconcileResponse, status_code=200, tags=['bookings'])
def bookings_internal_reconcile(payload: BookingsInternalReconcileRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> BookingsInternalReconcileResponse:
    """DB-010: Операция есть только в коде."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return BookingsInternalReconcileResponse(**values)

