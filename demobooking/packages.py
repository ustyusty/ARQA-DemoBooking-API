"""Explicit packages routes and models for static analysis."""
from datetime import date, datetime, timezone
from typing import Annotated, Literal
from fastapi import APIRouter, Body, Cookie, Header, HTTPException, Query
from pydantic import BaseModel, Field
from demobooking.shared import Contact, CardPayment, CashPayment, TreeNode

router = APIRouter()

class PackagesSearchRequest(BaseModel):
    """packages search: explicit request contract."""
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

class PackagesSearchResponse(BaseModel):
    """packages search: explicit response contract."""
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

@router.post('/api/v1/packages/search', response_model=PackagesSearchResponse, status_code=200, tags=['packages'])
def packages_search(payload: PackagesSearchRequest | None = Body(None), limit: int = Query(20, ge=1, le=100), campaign: str = Cookie('demo')) -> PackagesSearchResponse:
    """DB-081: Параметры или media type тела отличаются."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return PackagesSearchResponse(**values)

class PackagesCreateRequest(BaseModel):
    """packages create: explicit request contract."""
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

class PackagesCreateResponse(BaseModel):
    """packages create: explicit response contract."""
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

@router.post('/api/v1/packages/create', response_model=PackagesCreateResponse, status_code=200, tags=['packages'])
def packages_create(payload: PackagesCreateRequest | None = Body(None), limit: int = Query(20, ge=1, le=100), tenant: str = Query(...)) -> PackagesCreateResponse:
    """DB-082: Отличается обязательность."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return PackagesCreateResponse(**values)

class PackagesUpdateRequest(BaseModel):
    """packages update: explicit request contract."""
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

class PackagesUpdateResponse(BaseModel):
    """packages update: explicit response contract."""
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

@router.post('/api/v1/packages/update', response_model=PackagesUpdateResponse, status_code=200, tags=['packages'])
def packages_update(payload: PackagesUpdateRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> PackagesUpdateResponse:
    """DB-083: Отличается допустимость null."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return PackagesUpdateResponse(**values)

class PackagesQuoteRequest(BaseModel):
    """packages quote: explicit request contract."""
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

class PackagesQuoteResponse(BaseModel):
    """packages quote: explicit response contract."""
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

@router.post('/api/v1/packages/quote', response_model=PackagesQuoteResponse, status_code=200, tags=['packages'])
def packages_quote(payload: PackagesQuoteRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> PackagesQuoteResponse:
    """DB-084: Отличается тип, формат или enum."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return PackagesQuoteResponse(**values)

class PackagesConfirmRequest(BaseModel):
    """packages confirm: explicit request contract."""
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

class PackagesConfirmResponse(BaseModel):
    """packages confirm: explicit response contract."""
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

@router.post('/api/v1/packages/confirm', response_model=PackagesConfirmResponse, status_code=200, tags=['packages'])
def packages_confirm(payload: PackagesConfirmRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> PackagesConfirmResponse:
    """DB-085: В коде добавлено поле или тело."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return PackagesConfirmResponse(**values)

class PackagesCancelRequest(BaseModel):
    """packages cancel: explicit request contract."""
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

class PackagesCancelResponse(BaseModel):
    """packages cancel: explicit response contract."""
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

@router.post('/api/v1/packages/cancel', response_model=PackagesCancelResponse, status_code=200, tags=['packages'])
def packages_cancel(payload: PackagesCancelRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> PackagesCancelResponse:
    """DB-086: В коде отсутствует поле или тело."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return PackagesCancelResponse(**values)

class PackagesAvailabilityRequest(BaseModel):
    """packages availability: explicit request contract."""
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

class PackagesAvailabilityResponse(BaseModel):
    """packages availability: explicit response contract."""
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

@router.post('/api/v1/packages/availability', response_model=PackagesAvailabilityResponse, status_code=201, tags=['packages'])
def packages_availability(payload: PackagesAvailabilityRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> PackagesAvailabilityResponse:
    """DB-087: Отличаются коды ответа."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return PackagesAvailabilityResponse(**values)

class PackagesPreviewRequest(BaseModel):
    """packages preview: explicit request contract."""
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

class PackagesPreviewResponse(BaseModel):
    """packages preview: explicit response contract."""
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

@router.post('/api/v1/packages/preview', response_model=PackagesPreviewResponse, status_code=200, tags=['packages'])
def packages_preview(payload: PackagesPreviewRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> PackagesPreviewResponse:
    """DB-088: Несколько изменений во вложенных схемах."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return PackagesPreviewResponse(**values)

class PackagesValidateRequest(BaseModel):
    """packages validate: explicit request contract."""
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

class PackagesValidateResponse(BaseModel):
    """packages validate: explicit response contract."""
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

@router.post('/api/v1/packages/validate', response_model=PackagesValidateResponse, status_code=200, tags=['packages'])
def packages_validate(payload: PackagesValidateRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> PackagesValidateResponse:
    """DB-089: Контрольное совпадение."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return PackagesValidateResponse(**values)

class PackagesInternalReconcileRequest(BaseModel):
    """packages internal-reconcile: explicit request contract."""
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

class PackagesInternalReconcileResponse(BaseModel):
    """packages internal-reconcile: explicit response contract."""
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

@router.post('/api/v1/packages/internal-reconcile', response_model=PackagesInternalReconcileResponse, status_code=200, tags=['packages'])
def packages_internal_reconcile(payload: PackagesInternalReconcileRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> PackagesInternalReconcileResponse:
    """DB-090: Операция есть только в коде."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return PackagesInternalReconcileResponse(**values)

