"""
LLM integration module with mock and OpenAI support
وحدة تكامل نموذج اللغة مع الدعم الوهمي و OpenAI
"""

import logging
from typing import Dict, Any
from app.config import config
from app.schemas import QuoteRequest, QuoteResponse

# Configure logging / تكوين التسجيل
logger = logging.getLogger(__name__)


def mock_email_drafts(request: QuoteRequest, response: QuoteResponse) -> Dict[str, str]:
    """
    Generate deterministic mock email drafts in Arabic and English
    إنشاء مسودات بريد إلكتروني وهمية محددة باللغتين العربية والإنجليزية
    
    Args:
        request: The original quote request / طلب التسعير الأصلي
        response: The calculated quote response / استجابة التسعير المحسوبة
        
    Returns:
        Dictionary with 'ar' and 'en' email drafts / قاموس مع مسودات البريد 'ar' و 'en'
    """
    
    # Extract client info / استخراج معلومات العميل
    client_name = request.client.name
    currency = response.totals.currency
    subtotal = response.totals.subtotal
    
    # Build items summary / بناء ملخص العناصر
    items_summary_ar = []
    items_summary_en = []
    
    for item in response.items:
        # Arabic summary / الملخص العربي
        desc_ar = item.description or "بدون وصف"
        items_summary_ar.append(
            f"• {item.sku}: {desc_ar} - الكمية: {item.qty} - سعر الوحدة: {item.unit_price_with_margin:.2f} {currency} - المجموع: {item.line_subtotal:.2f} {currency}"
        )
        
        # English summary / الملخص الإنجليزي
        desc_en = item.description or "No description"
        items_summary_en.append(
            f"• {item.sku}: {desc_en} - Qty: {item.qty} - Unit Price: {item.unit_price_with_margin:.2f} {currency} - Total: {item.line_subtotal:.2f} {currency}"
        )
    
    # Arabic email draft / مسودة البريد العربي
    arabic_draft = f"""الموضوع: عرض سعر من خدمة التسعير

عزيزي/عزيزتي {client_name}،

يسرنا أن نقدم لكم عرض السعر التالي:

العناصر المطلوبة:
{chr(10).join(items_summary_ar)}

المجموع الفرعي: {subtotal:.2f} {currency}"""

    if request.notes:
        arabic_draft += f"\n\nملاحظات إضافية:\n{request.notes}"
    
    if request.delivery_terms:
        arabic_draft += f"\n\nشروط التسليم:\n{request.delivery_terms}"
    
    arabic_draft += "\n\nشكراً لاختياركم خدماتنا.\n\nمع أطيب التحيات،\nفريق خدمة التسعير"
    
    # English email draft / مسودة البريد الإنجليزي
    english_draft = f"""Subject: Price Quote from Quotation Service

Dear {client_name},

We are pleased to provide you with the following price quote:

Requested Items:
{chr(10).join(items_summary_en)}

Subtotal: {subtotal:.2f} {currency}"""

    if request.notes:
        english_draft += f"\n\nAdditional Notes:\n{request.notes}"
    
    if request.delivery_terms:
        english_draft += f"\n\nDelivery Terms:\n{request.delivery_terms}"
    
    english_draft += "\n\nThank you for choosing our services.\n\nBest regards,\nQuotation Service Team"
    
    return {
        "ar": arabic_draft,
        "en": english_draft
    }


def openai_email_drafts(request: QuoteRequest, response: QuoteResponse) -> Dict[str, str]:
    """
    Generate email drafts using OpenAI API with fallback to mock
    إنشاء مسودات البريد باستخدام OpenAI API مع العودة للوهمي
    
    Args:
        request: The original quote request / طلب التسعير الأصلي
        response: The calculated quote response / استجابة التسعير المحسوبة
        
    Returns:
        Dictionary with 'ar' and 'en' email drafts / قاموس مع مسودات البريد 'ar' و 'en'
    """
    
    # Check if OpenAI is available / التحقق من توفر OpenAI
    if not config.get_openai_available():
        logger.info("OpenAI not available, falling back to mock drafts")
        return mock_email_drafts(request, response)
    
    try:
        import openai
        
        # Initialize OpenAI client / تهيئة عميل OpenAI
        client = openai.OpenAI(api_key=config.OPENAI_API_KEY)
        
        # Prepare context for OpenAI / إعداد السياق لـ OpenAI
        items_context = []
        for item in response.items:
            items_context.append({
                "sku": item.sku,
                "description": item.description,
                "qty": item.qty,
                "unit_price": item.unit_price_with_margin,
                "line_total": item.line_subtotal
            })
        
        context = {
            "customer_name": request.customer.name,
            "items": items_context,
            "subtotal": response.totals.subtotal,
            "currency": response.totals.currency,
            "notes": request.notes,
            "terms": request.terms
        }
        
        # Generate Arabic draft / إنشاء المسودة العربية
        arabic_prompt = f"""
        Generate a professional Arabic email draft for a price quotation with the following details:
        Customer: {context['customer_name']}
        Items: {context['items']}
        Subtotal: {context['subtotal']} {context['currency']}
        Notes: {context['notes'] or 'None'}
        Terms: {context['terms'] or 'Default terms'}
        
        Make it professional and include proper Arabic business formatting.
        """
        
        arabic_response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": arabic_prompt}],
            max_tokens=500,
            temperature=0.7
        )
        
        # Generate English draft / إنشاء المسودة الإنجليزية
        english_prompt = f"""
        Generate a professional English email draft for a price quotation with the following details:
        Customer: {context['customer_name']}
        Items: {context['items']}
        Subtotal: {context['subtotal']} {context['currency']}
        Notes: {context['notes'] or 'None'}
        Terms: {context['terms'] or 'Default terms'}
        
        Make it professional and include proper business formatting.
        """
        
        english_response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": english_prompt}],
            max_tokens=500,
            temperature=0.7
        )
        
        return {
            "ar": arabic_response.choices[0].message.content.strip(),
            "en": english_response.choices[0].message.content.strip()
        }
        
    except Exception as e:
        logger.error(f"OpenAI API error: {e}, falling back to mock drafts")
        return mock_email_drafts(request, response)


def generate_email_drafts(request: QuoteRequest, response: QuoteResponse) -> Dict[str, str]:
    """
    Main function to generate email drafts (mock or OpenAI based on config)
    الوظيفة الرئيسية لإنشاء مسودات البريد الإلكتروني (وهمي أو OpenAI حسب التكوين)
    
    Args:
        request: The original quote request / طلب التسعير الأصلي
        response: The calculated quote response / استجابة التسعير المحسوبة
        
    Returns:
        Dictionary with 'ar' and 'en' email drafts / قاموس مع مسودات البريد 'ar' و 'en'
    """
    
    if config.USE_MOCK_LLM or not config.get_openai_available():
        return mock_email_drafts(request, response)
    else:
        return openai_email_drafts(request, response)
