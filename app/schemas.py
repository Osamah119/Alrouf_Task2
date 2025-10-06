"""
Pydantic v2 models for the quotation service
نماذج Pydantic v2 لخدمة التسعير
"""

from pydantic import BaseModel, Field, EmailStr, field_validator
from typing import Optional, List
from decimal import Decimal


class Client(BaseModel):
    """
    Client information model
    نموذج معلومات العميل
    """
    name: str = Field(..., description="Client name / اسم العميل")
    contact: Optional[EmailStr] = Field(None, description="Client contact email / بريد العميل الإلكتروني")
    lang: Optional[str] = Field("ar", description="Preferred language (ar/en) / اللغة المفضلة")


class QuoteItem(BaseModel):
    """
    Individual quote item model
    نموذج عنصر التسعير الفردي
    """
    sku: str = Field(..., description="Stock keeping unit / رمز المنتج")
    description: Optional[str] = Field(None, description="Item description / وصف المنتج")
    qty: int = Field(..., ge=1, description="Quantity / الكمية")
    unit_cost: float = Field(..., ge=0, description="Unit cost / تكلفة الوحدة")
    margin_pct: float = Field(0.0, ge=0, description="Margin percentage / نسبة الهامش")
    discount_pct: float = Field(0.0, ge=0, le=100, description="Discount percentage / نسبة الخصم")


class QuoteRequest(BaseModel):
    """
    Complete quote request model
    نموذج طلب التسعير الكامل
    """
    client: Client
    currency: Optional[str] = Field("SAR", description="Currency code / رمز العملة")
    items: List[QuoteItem] = Field(..., min_length=1, description="Quote items / عناصر التسعير")
    notes: Optional[str] = Field(None, description="Additional notes / ملاحظات إضافية")
    delivery_terms: Optional[str] = Field(
        "DAP, 2 weeks",
        description="Delivery terms / شروط التسليم"
    )

    @field_validator('currency')
    @classmethod
    def currency_uppercase(cls, v):
        return v.upper() if v else "SAR"


class QuoteItemResponse(BaseModel):
    """
    Quote item response with calculated values
    استجابة عنصر التسعير مع القيم المحسوبة
    """
    sku: str
    description: Optional[str]
    qty: int
    unit_cost: float
    margin_pct: float
    discount_pct: float
    unit_price_with_margin: float
    line_subtotal: float


class QuoteTotals(BaseModel):
    """
    Quote totals model
    نموذج مجاميع التسعير
    """
    subtotal: float
    currency: str


class EmailDrafts(BaseModel):
    """
    Bilingual email drafts
    مسودات البريد الإلكتروني ثنائية اللغة
    """
    ar: str = Field(..., description="Arabic email draft / مسودة البريد باللغة العربية")
    en: str = Field(..., description="English email draft / مسودة البريد باللغة الإنجليزية")


class QuoteResponse(BaseModel):
    """
    Complete quote response model
    نموذج استجابة التسعير الكاملة
    """
    items: List[QuoteItemResponse]
    totals: QuoteTotals
    drafts: EmailDrafts
