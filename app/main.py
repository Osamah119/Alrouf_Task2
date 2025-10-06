"""
FastAPI application for quotation service
تطبيق FastAPI لخدمة التسعير
"""

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import logging
from typing import List

from app.config import config
from app.schemas import QuoteRequest, QuoteResponse, QuoteItemResponse, QuoteTotals, EmailDrafts
from app.llm import generate_email_drafts

# Configure logging / تكوين التسجيل
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create FastAPI app / إنشاء تطبيق FastAPI
app = FastAPI(
    title=config.APP_TITLE,
    version=config.APP_VERSION,
    description=config.APP_DESCRIPTION,
    docs_url="/docs",
    redoc_url="/redoc"
)

# Mount static files / تثبيت الملفات الثابتة
try:
    app.mount("/static", StaticFiles(directory="app/static"), name="static")
except RuntimeError:
    # Handle case where static directory doesn't exist yet
    logger.warning("Static directory not found, skipping static file mounting")


def _round2(value: float) -> float:
    """
    Round a value to 2 decimal places
    تقريب قيمة إلى منزلتين عشريتين
    
    Args:
        value: The value to round / القيمة المراد تقريبها
        
    Returns:
        Rounded value / القيمة المقربة
    """
    return round(value, 2)


def calculate_line_pricing(
    qty: int,
    unit_cost: float,
    margin_pct: float,
    discount_pct: float
) -> tuple[float, float]:
    """
    Calculate unit price with margin and line subtotal
    حساب سعر الوحدة مع الهامش ومجموع الخط الفرعي
    
    Args:
        qty: Quantity / الكمية
        unit_cost: Unit cost / تكلفة الوحدة
        margin_pct: Margin percentage / نسبة الهامش
        discount_pct: Discount percentage / نسبة الخصم
        
    Returns:
        Tuple of (unit_price_with_margin, line_subtotal) / مجموعة من (سعر_الوحدة_مع_الهامش، المجموع_الفرعي_للخط)
    """
    # Calculate unit price with margin / حساب سعر الوحدة مع الهامش
    unit_with_margin = unit_cost * (1 + margin_pct / 100)
    
    # Calculate line subtotal with discount / حساب المجموع الفرعي للخط مع الخصم
    line_subtotal = qty * unit_with_margin * (1 - discount_pct / 100)
    
    return _round2(unit_with_margin), _round2(line_subtotal)


@app.get("/", response_class=HTMLResponse)
async def get_index():
    """
    Serve the main HTML page
    تقديم الصفحة الرئيسية HTML
    """
    try:
        with open("app/static/index.html", "r", encoding="utf-8") as f:
            return HTMLResponse(content=f.read())
    except FileNotFoundError:
        return HTMLResponse(content="""
        <html>
            <head><title>Quotation Service</title></head>
            <body>
                <h1>Quotation Service / خدمة التسعير</h1>
                <p>API Documentation: <a href="/docs">/docs</a></p>
                <p>Alternative Documentation: <a href="/redoc">/redoc</a></p>
            </body>
        </html>
        """)


@app.post("/quote", response_model=QuoteResponse)
async def create_quote(request: QuoteRequest):
    """
    Create a quote with pricing calculations and bilingual email drafts
    إنشاء عرض سعر مع حسابات التسعير ومسودات البريد الإلكتروني ثنائية اللغة
    
    Args:
        request: Quote request data / بيانات طلب التسعير
        
    Returns:
        Quote response with calculations and email drafts / استجابة التسعير مع الحسابات ومسودات البريد
        
    Raises:
        HTTPException: If validation fails / في حالة فشل التحقق
    """
    
    try:
        # Validate items not empty (should be handled by Pydantic, but double-check)
        # التحقق من عدم كون العناصر فارغة (يجب أن يتعامل معها Pydantic، ولكن تحقق مرة أخرى)
        if not request.items:
            raise HTTPException(status_code=400, detail="Items list cannot be empty / قائمة العناصر لا يمكن أن تكون فارغة")
        
        # Process each item / معالجة كل عنصر
        processed_items: List[QuoteItemResponse] = []
        total_subtotal = 0.0
        
        for item in request.items:
            # Apply default margin if not specified / تطبيق الهامش الافتراضي إذا لم يتم تحديده
            margin_pct = item.margin_pct if item.margin_pct is not None else config.DEFAULT_MARGIN_PCT
            
            # Calculate pricing / حساب التسعير
            unit_price_with_margin, line_subtotal = calculate_line_pricing(
                qty=item.qty,
                unit_cost=item.unit_cost,
                margin_pct=margin_pct,
                discount_pct=item.discount_pct
            )
            
            # Create response item / إنشاء عنصر الاستجابة
            processed_item = QuoteItemResponse(
                sku=item.sku,
                description=item.description,
                qty=item.qty,
                unit_cost=_round2(item.unit_cost),
                margin_pct=_round2(margin_pct),
                discount_pct=_round2(item.discount_pct),
                unit_price_with_margin=unit_price_with_margin,
                line_subtotal=line_subtotal
            )
            
            processed_items.append(processed_item)
            total_subtotal += line_subtotal
        
        # Create totals / إنشاء المجاميع
        totals = QuoteTotals(
            subtotal=_round2(total_subtotal),
            currency=request.currency or config.DEFAULT_CURRENCY
        )
        
        # Create initial response for LLM processing / إنشاء استجابة أولية لمعالجة نموذج اللغة
        quote_response = QuoteResponse(
            items=processed_items,
            totals=totals,
            drafts=EmailDrafts(ar="", en="")  # Temporary empty drafts / مسودات فارغة مؤقتة
        )
        
        # Generate email drafts / إنشاء مسودات البريد الإلكتروني
        try:
            email_drafts = generate_email_drafts(request, quote_response)
            quote_response.drafts = EmailDrafts(
                ar=email_drafts["ar"],
                en=email_drafts["en"]
            )
        except Exception as e:
            logger.error(f"Error generating email drafts: {e}")
            # Provide fallback drafts / توفير مسودات احتياطية
            quote_response.drafts = EmailDrafts(
                ar=f"عذراً، حدث خطأ في إنشاء مسودة البريد العربي. إجمالي العرض: {totals.subtotal} {totals.currency}",
                en=f"Sorry, an error occurred generating the English email draft. Quote total: {totals.subtotal} {totals.currency}"
            )
        
        logger.info(f"Generated quote for client: {request.client.name}, total: {totals.subtotal} {totals.currency}")
        return quote_response
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Unexpected error processing quote: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Internal server error processing quote / خطأ داخلي في الخادم أثناء معالجة التسعير: {str(e)}"
        )


@app.get("/health")
async def health_check():
    """
    Health check endpoint
    نقطة فحص الحالة الصحية
    """
    return {
        "status": "healthy",
        "service": "quotation-service",
        "version": config.APP_VERSION,
        "llm_mode": "mock" if config.USE_MOCK_LLM else "openai",
        "openai_available": config.get_openai_available()
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
