"""Explicit payments routes and models for static analysis."""
from datetime import date, datetime, timezone
from typing import Annotated, Literal
from fastapi import APIRouter, Body, Cookie, Header, HTTPException, Query
from pydantic import BaseModel, Field
from demobooking.shared import Contact, CardPayment, CashPayment, TreeNode

router = APIRouter()

class PaymentsSearchRequest(BaseModel):
    """payments search: explicit request contract."""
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

class PaymentsSearchResponse(BaseModel):
    """payments search: explicit response contract."""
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

@router.post('/api/v1/payments/search', response_model=PaymentsSearchResponse, status_code=200, tags=['payments'])
def payments_search(payload: PaymentsSearchRequest | None = Body(None), limit: int = Query(20, ge=1, le=100), campaign: str = Header('demo')) -> PaymentsSearchResponse:
    """DB-041: Параметры или media type тела отличаются."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return PaymentsSearchResponse(**values)

class PaymentsCreateRequest(BaseModel):
    """payments create: explicit request contract."""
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

class PaymentsCreateResponse(BaseModel):
    """payments create: explicit response contract."""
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

@router.post('/api/v1/payments/create', response_model=PaymentsCreateResponse, status_code=200, tags=['payments'])
def payments_create(payload: PaymentsCreateRequest, limit: int = Query(20, ge=1, le=100)) -> PaymentsCreateResponse:
    """DB-042: Отличается обязательность."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return PaymentsCreateResponse(**values)

class PaymentsUpdateRequest(BaseModel):
    """payments update: explicit request contract."""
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

class PaymentsUpdateResponse(BaseModel):
    """payments update: explicit response contract."""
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

@router.post('/api/v1/payments/update', response_model=PaymentsUpdateResponse, status_code=200, tags=['payments'])
def payments_update(payload: PaymentsUpdateRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> PaymentsUpdateResponse:
    """DB-043: Отличается допустимость null."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return PaymentsUpdateResponse(**values)

class PaymentsQuoteRequest(BaseModel):
    """payments quote: explicit request contract."""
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

class PaymentsQuoteResponse(BaseModel):
    """payments quote: explicit response contract."""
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

@router.post('/api/v1/payments/quote', response_model=PaymentsQuoteResponse, status_code=200, tags=['payments'])
def payments_quote(payload: PaymentsQuoteRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> PaymentsQuoteResponse:
    """DB-044: Отличается тип, формат или enum."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return PaymentsQuoteResponse(**values)

class PaymentsConfirmRequest(BaseModel):
    """payments confirm: explicit request contract."""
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

class PaymentsConfirmResponse(BaseModel):
    """payments confirm: explicit response contract."""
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

@router.post('/api/v1/payments/confirm', response_model=PaymentsConfirmResponse, status_code=200, tags=['payments'])
def payments_confirm(payload: PaymentsConfirmRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> PaymentsConfirmResponse:
    """DB-045: В коде добавлено поле или тело."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return PaymentsConfirmResponse(**values)

class PaymentsCancelRequest(BaseModel):
    """payments cancel: explicit request contract."""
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

class PaymentsCancelResponse(BaseModel):
    """payments cancel: explicit response contract."""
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

@router.post('/api/v1/payments/cancel', response_model=PaymentsCancelResponse, status_code=200, tags=['payments'])
def payments_cancel(payload: PaymentsCancelRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> PaymentsCancelResponse:
    """DB-046: В коде отсутствует поле или тело."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return PaymentsCancelResponse(**values)

class PaymentsAvailabilityRequest(BaseModel):
    """payments availability: explicit request contract."""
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

class PaymentsAvailabilityResponse(BaseModel):
    """payments availability: explicit response contract."""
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

@router.post('/api/v1/payments/availability', response_model=PaymentsAvailabilityResponse, status_code=201, tags=['payments'])
def payments_availability(payload: PaymentsAvailabilityRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> PaymentsAvailabilityResponse:
    """DB-047: Отличаются коды ответа."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return PaymentsAvailabilityResponse(**values)

class PaymentsPreviewRequest(BaseModel):
    """payments preview: explicit request contract."""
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

class PaymentsPreviewResponse(BaseModel):
    """payments preview: explicit response contract."""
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

@router.post('/api/v1/payments/preview', response_model=PaymentsPreviewResponse, status_code=200, tags=['payments'])
def payments_preview(payload: PaymentsPreviewRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> PaymentsPreviewResponse:
    """DB-048: Несколько изменений во вложенных схемах."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return PaymentsPreviewResponse(**values)

class PaymentsValidateRequest(BaseModel):
    """payments validate: explicit request contract."""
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

class PaymentsValidateResponse(BaseModel):
    """payments validate: explicit response contract."""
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

@router.post('/api/v1/payments/validate', response_model=PaymentsValidateResponse, status_code=200, tags=['payments'])
def payments_validate(payload: PaymentsValidateRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> PaymentsValidateResponse:
    """DB-049: Контрольное совпадение."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return PaymentsValidateResponse(**values)

class PaymentsInternalReconcileRequest(BaseModel):
    """payments internal-reconcile: explicit request contract."""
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

class PaymentsInternalReconcileResponse(BaseModel):
    """payments internal-reconcile: explicit response contract."""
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

@router.post('/api/v1/payments/internal-reconcile', response_model=PaymentsInternalReconcileResponse, status_code=200, tags=['payments'])
def payments_internal_reconcile(payload: PaymentsInternalReconcileRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> PaymentsInternalReconcileResponse:
    """DB-050: Операция есть только в коде."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return PaymentsInternalReconcileResponse(**values)

