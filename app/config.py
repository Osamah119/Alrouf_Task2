"""
Configuration management for the quotation service
إدارة التكوين لخدمة التسعير
"""

import os
from typing import Optional


class Config:
    """
    Application configuration class
    فئة تكوين التطبيق
    """
    
    # LLM Configuration / تكوين نموذج اللغة
    USE_MOCK_LLM: bool = os.getenv("USE_MOCK_LLM", "true").lower() in ("true", "1", "yes")
    OPENAI_API_KEY: Optional[str] = os.getenv("OPENAI_API_KEY")
    
    # Business Configuration / التكوين التجاري
    DEFAULT_CURRENCY: str = os.getenv("DEFAULT_CURRENCY", "SAR")
    DEFAULT_MARGIN_PCT: float = float(os.getenv("DEFAULT_MARGIN_PCT", "0.0"))
    
    # Application Configuration / تكوين التطبيق
    APP_TITLE: str = "Quotation Service / خدمة التسعير"
    APP_VERSION: str = "1.0.0"
    APP_DESCRIPTION: str = """
    A bilingual quotation pricing microservice that computes line pricing and totals.
    خدمة مايكرو ثنائية اللغة للتسعير تحسب أسعار الخطوط والمجاميع.
    
    Features / الميزات:
    - Pricing calculations with margin and discount / حسابات التسعير مع الهامش والخصم
    - Bilingual email drafts (Arabic + English) / مسودات بريد إلكتروني ثنائية اللغة (عربي + إنجليزي)
    - Offline operation with mock LLM / تشغيل بدون اتصال مع نموذج لغة وهمي
    - Optional OpenAI integration / تكامل اختياري مع OpenAI
    """
    
    @classmethod
    def get_openai_available(cls) -> bool:
        """
        Check if OpenAI integration is available
        التحقق من توفر تكامل OpenAI
        """
        return bool(cls.OPENAI_API_KEY and not cls.USE_MOCK_LLM)


# Global configuration instance / مثيل التكوين العام
config = Config()
