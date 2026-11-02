"""Explicit invoices routes and models for static analysis."""
from datetime import date, datetime, timezone
from typing import Annotated, Literal
from fastapi import APIRouter, Body, Cookie, Header, HTTPException, Query
from pydantic import BaseModel, Field
from demobooking.shared import Contact, CardPayment, CashPayment, TreeNode

router = APIRouter()

class InvoicesSearchRequest(BaseModel):
    """invoices search: explicit request contract."""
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

class InvoicesSearchResponse(BaseModel):
    """invoices search: explicit response contract."""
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

@router.post('/api/v1/invoices/search', response_model=InvoicesSearchResponse, status_code=200, tags=['invoices'])
def invoices_search(payload: InvoicesSearchRequest | None = Body(None), limit: int = Query(20, ge=1, le=100), campaign: str = Cookie('demo')) -> InvoicesSearchResponse:
    """DB-051: Параметры или media type тела отличаются."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return InvoicesSearchResponse(**values)

class InvoicesCreateRequest(BaseModel):
    """invoices create: explicit request contract."""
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

class InvoicesCreateResponse(BaseModel):
    """invoices create: explicit response contract."""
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

@router.post('/api/v1/invoices/create', response_model=InvoicesCreateResponse, status_code=200, tags=['invoices'])
def invoices_create(payload: InvoicesCreateRequest | None = Body(None), limit: int = Query(20, ge=1, le=100), tenant: str = Query(...)) -> InvoicesCreateResponse:
    """DB-052: Отличается обязательность."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return InvoicesCreateResponse(**values)

class InvoicesUpdateRequest(BaseModel):
    """invoices update: explicit request contract."""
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

class InvoicesUpdateResponse(BaseModel):
    """invoices update: explicit response contract."""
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

@router.post('/api/v1/invoices/update', response_model=InvoicesUpdateResponse, status_code=200, tags=['invoices'])
def invoices_update(payload: InvoicesUpdateRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> InvoicesUpdateResponse:
    """DB-053: Отличается допустимость null."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return InvoicesUpdateResponse(**values)

class InvoicesQuoteRequest(BaseModel):
    """invoices quote: explicit request contract."""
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

class InvoicesQuoteResponse(BaseModel):
    """invoices quote: explicit response contract."""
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

@router.post('/api/v1/invoices/quote', response_model=InvoicesQuoteResponse, status_code=200, tags=['invoices'])
def invoices_quote(payload: InvoicesQuoteRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> InvoicesQuoteResponse:
    """DB-054: Отличается тип, формат или enum."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return InvoicesQuoteResponse(**values)

class InvoicesConfirmRequest(BaseModel):
    """invoices confirm: explicit request contract."""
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

class InvoicesConfirmResponse(BaseModel):
    """invoices confirm: explicit response contract."""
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

@router.post('/api/v1/invoices/confirm', response_model=InvoicesConfirmResponse, status_code=200, tags=['invoices'])
def invoices_confirm(payload: InvoicesConfirmRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> InvoicesConfirmResponse:
    """DB-055: В коде добавлено поле или тело."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return InvoicesConfirmResponse(**values)

class InvoicesCancelRequest(BaseModel):
    """invoices cancel: explicit request contract."""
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

class InvoicesCancelResponse(BaseModel):
    """invoices cancel: explicit response contract."""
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

@router.post('/api/v1/invoices/cancel', response_model=InvoicesCancelResponse, status_code=200, tags=['invoices'])
def invoices_cancel(limit: int = Query(20, ge=1, le=100)) -> InvoicesCancelResponse:
    """DB-056: В коде отсутствует поле или тело."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    return InvoicesCancelResponse()

class InvoicesAvailabilityRequest(BaseModel):
    """invoices availability: explicit request contract."""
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

class InvoicesAvailabilityResponse(BaseModel):
    """invoices availability: explicit response contract."""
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

@router.post('/api/v1/invoices/availability', response_model=InvoicesAvailabilityResponse, status_code=201, tags=['invoices'])
def invoices_availability(payload: InvoicesAvailabilityRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> InvoicesAvailabilityResponse:
    """DB-057: Отличаются коды ответа."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return InvoicesAvailabilityResponse(**values)

class InvoicesPreviewRequest(BaseModel):
    """invoices preview: explicit request contract."""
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

class InvoicesPreviewResponse(BaseModel):
    """invoices preview: explicit response contract."""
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

@router.post('/api/v1/invoices/preview', response_model=InvoicesPreviewResponse, status_code=200, tags=['invoices'])
def invoices_preview(payload: InvoicesPreviewRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> InvoicesPreviewResponse:
    """DB-058: Несколько изменений во вложенных схемах."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return InvoicesPreviewResponse(**values)

class InvoicesValidateRequest(BaseModel):
    """invoices validate: explicit request contract."""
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

class InvoicesValidateResponse(BaseModel):
    """invoices validate: explicit response contract."""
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

@router.post('/api/v1/invoices/validate', response_model=InvoicesValidateResponse, status_code=200, tags=['invoices'])
def invoices_validate(payload: InvoicesValidateRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> InvoicesValidateResponse:
    """DB-059: Контрольное совпадение."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return InvoicesValidateResponse(**values)

class InvoicesInternalReconcileRequest(BaseModel):
    """invoices internal-reconcile: explicit request contract."""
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

class InvoicesInternalReconcileResponse(BaseModel):
    """invoices internal-reconcile: explicit response contract."""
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

@router.post('/api/v1/invoices/internal-reconcile', response_model=InvoicesInternalReconcileResponse, status_code=200, tags=['invoices'])
def invoices_internal_reconcile(payload: InvoicesInternalReconcileRequest | None = Body(None), limit: int = Query(20, ge=1, le=100)) -> InvoicesInternalReconcileResponse:
    """DB-060: Операция есть только в коде."""
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail='limit outside 1..100')
    values = payload.model_dump() if payload is not None else {}
    return InvoicesInternalReconcileResponse(**values)

