"""
Comprehensive tests for the quotation service
اختبارات شاملة لخدمة التسعير
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.config import config
import json

# Create test client / إنشاء عميل اختبار
client = TestClient(app)


class TestQuoteEndpoint:
    """Test cases for the /quote endpoint / حالات اختبار نقطة النهاية /quote"""
    
    def test_basic_math_no_discount(self):
        """
        Test basic pricing calculation without discount
        اختبار حساب التسعير الأساسي بدون خصم
        Input: qty=10, unit_cost=100, margin_pct=20 → unit_with_margin=120, line=1200, subtotal=1200
        """
        request_data = {
            "client": {"name": "Test Client", "contact": "test@example.com", "lang": "en"},
            "currency": "SAR",
            "items": [{
                "sku": "TEST-001",
                "description": "Test Product",
                "qty": 10,
                "unit_cost": 100.0,
                "margin_pct": 20.0,
                "discount_pct": 0.0
            }]
        }
        
        response = client.post("/quote", json=request_data)
        assert response.status_code == 200
        
        data = response.json()
        item = data["items"][0]
        
        # Check calculations / فحص الحسابات
        assert item["unit_price_with_margin"] == 120.0  # 100 * (1 + 20/100) = 120
        assert item["line_subtotal"] == 1200.0  # 10 * 120 * (1 - 0/100) = 1200
        assert data["totals"]["subtotal"] == 1200.0
        assert data["totals"]["currency"] == "SAR"
    
    def test_with_discount(self):
        """
        Test pricing calculation with discount
        اختبار حساب التسعير مع الخصم
        Input: qty=5, unit_cost=80, margin_pct=25, discount_pct=10 → unit_with_margin=100, line=450, subtotal=450
        """
        request_data = {
            "client": {"name": "Test Customer"},
            "currency": "USD",
            "items": [{
                "sku": "TEST-002",
                "description": "Test Product with Discount",
                "qty": 5,
                "unit_cost": 80.0,
                "margin_pct": 25.0,
                "discount_pct": 10.0
            }]
        }
        
        response = client.post("/quote", json=request_data)
        assert response.status_code == 200
        
        data = response.json()
        item = data["items"][0]
        
        # Check calculations / فحص الحسابات
        assert item["unit_price_with_margin"] == 100.0  # 80 * (1 + 25/100) = 100
        assert item["line_subtotal"] == 450.0  # 5 * 100 * (1 - 10/100) = 450
        assert data["totals"]["subtotal"] == 450.0
        assert data["totals"]["currency"] == "USD"
    
    def test_multiple_items(self):
        """
        Test calculation with multiple items
        اختبار الحساب مع عناصر متعددة
        """
        request_data = {
            "client": {"name": "Multi Item Customer"},
            "items": [
                {
                    "sku": "ITEM-001",
                    "qty": 2,
                    "unit_cost": 50.0,
                    "margin_pct": 10.0,
                    "discount_pct": 0.0
                },
                {
                    "sku": "ITEM-002",
                    "qty": 3,
                    "unit_cost": 30.0,
                    "margin_pct": 15.0,
                    "discount_pct": 5.0
                }
            ]
        }
        
        response = client.post("/quote", json=request_data)
        assert response.status_code == 200
        
        data = response.json()
        
        # First item: 2 * 50 * 1.1 * 1.0 = 110
        assert data["items"][0]["line_subtotal"] == 110.0
        
        # Second item: 3 * 30 * 1.15 * 0.95 = 98.325 ≈ 98.32
        item2_total = data["items"][1]["line_subtotal"]
        assert abs(item2_total - 98.32) < 0.01
        
        expected_total = 110.0 + item2_total
        assert abs(data["totals"]["subtotal"] - expected_total) < 0.01
    
    def test_endpoint_happy_path(self):
        """
        Test complete endpoint functionality with all fields using exact task requirements
        اختبار وظيفة النقطة النهائية الكاملة مع جميع الحقول باستخدام متطلبات المهمة الدقيقة
        """
        request_data = {
            "client": {
                "name": "Gulf Eng.",
                "contact": "omar@client.com",
                "lang": "en"
            },
            "currency": "SAR",
            "items": [
                {
                    "sku": "ALR-SL-90W",
                    "qty": 120,
                    "unit_cost": 240.0,
                    "margin_pct": 22
                },
                {
                    "sku": "ALR-OBL-12V", 
                    "qty": 40,
                    "unit_cost": 95.5,
                    "margin_pct": 18
                }
            ],
            "delivery_terms": "DAP Dammam, 4 weeks",
            "notes": "Client asked for spec compliance with Tarsheed."
        }
        
        response = client.post("/quote", json=request_data)
        assert response.status_code == 200
        
        data = response.json()
        
        # Verify structure / التحقق من البنية
        assert "items" in data
        assert "totals" in data
        assert "drafts" in data
        
        # Verify items / التحقق من العناصر
        assert len(data["items"]) == 2
        
        # Verify calculations for task example / التحقق من حسابات مثال المهمة
        # Item 1: ALR-SL-90W: 120 * 240.0 * (1 + 22/100) = 120 * 292.8 = 35136.0
        item1 = data["items"][0]
        assert item1["sku"] == "ALR-SL-90W"
        assert item1["unit_price_with_margin"] == 292.8  # 240 * 1.22
        assert item1["line_subtotal"] == 35136.0
        
        # Item 2: ALR-OBL-12V: 40 * 95.5 * (1 + 18/100) = 40 * 112.69 = 4507.6  
        item2 = data["items"][1]
        assert item2["sku"] == "ALR-OBL-12V"
        assert abs(item2["unit_price_with_margin"] - 112.69) < 0.01  # 95.5 * 1.18
        assert abs(item2["line_subtotal"] - 4507.6) < 0.1
        
        # Total: 35136.0 + 4507.6 = 39643.6
        expected_total = 35136.0 + item2["line_subtotal"] 
        assert abs(data["totals"]["subtotal"] - expected_total) < 0.1
        
        # Verify email drafts exist / التحقق من وجود مسودات البريد الإلكتروني
        assert "ar" in data["drafts"]
        assert "en" in data["drafts"]
        assert len(data["drafts"]["ar"]) > 0
        assert len(data["drafts"]["en"]) > 0
        
        # Check that client name appears in drafts / فحص ظهور اسم العميل في المسودات
        assert "Gulf Eng." in data["drafts"]["ar"]
        assert "Gulf Eng." in data["drafts"]["en"]
        
        # Check that notes appear in drafts / فحص ظهور الملاحظات في المسودات
        assert "Tarsheed" in data["drafts"]["ar"] or "Tarsheed" in data["drafts"]["en"]
    
    def test_empty_items_validation(self):
        """
        Test validation for empty items list
        اختبار التحقق من قائمة العناصر الفارغة
        """
        request_data = {
            "client": {"name": "Test Client"},
            "items": []
        }
        
        response = client.post("/quote", json=request_data)
        assert response.status_code == 422  # Pydantic validation error / خطأ تحقق Pydantic
    
    def test_missing_customer_name(self):
        """
        Test validation for missing customer name
        اختبار التحقق من اسم العميل المفقود
        """
        request_data = {
            "client": {"email": "test@example.com"},
            "items": [{
                "sku": "TEST-001",
                "qty": 1,
                "unit_cost": 100.0
            }]
        }
        
        response = client.post("/quote", json=request_data)
        assert response.status_code == 422  # Validation error / خطأ التحقق
    
    def test_invalid_quantity(self):
        """
        Test validation for invalid quantity (less than 1)
        اختبار التحقق من الكمية غير الصالحة (أقل من 1)
        """
        request_data = {
            "client": {"name": "Test Customer"},
            "items": [{
                "sku": "TEST-001",
                "qty": 0,  # Invalid quantity / كمية غير صالحة
                "unit_cost": 100.0
            }]
        }
        
        response = client.post("/quote", json=request_data)
        assert response.status_code == 422  # Validation error / خطأ التحقق
    
    def test_negative_unit_cost(self):
        """
        Test validation for negative unit cost
        اختبار التحقق من التكلفة السالبة للوحدة
        """
        request_data = {
            "client": {"name": "Test Customer"},
            "items": [{
                "sku": "TEST-001",
                "qty": 1,
                "unit_cost": -50.0  # Invalid negative cost / تكلفة سالبة غير صالحة
            }]
        }
        
        response = client.post("/quote", json=request_data)
        assert response.status_code == 422  # Validation error / خطأ التحقق
    
    def test_invalid_discount_percentage(self):
        """
        Test validation for invalid discount percentage (over 100%)
        اختبار التحقق من نسبة الخصم غير الصالحة (أكثر من 100%)
        """
        request_data = {
            "client": {"name": "Test Customer"},
            "items": [{
                "sku": "TEST-001",
                "qty": 1,
                "unit_cost": 100.0,
                "discount_pct": 150.0  # Invalid discount over 100% / خصم غير صالح أكثر من 100%
            }]
        }
        
        response = client.post("/quote", json=request_data)
        assert response.status_code == 422  # Validation error / خطأ التحقق
    
    def test_currency_defaulting(self):
        """
        Test that currency defaults to SAR when omitted
        اختبار أن العملة تستخدم الريال السعودي كافتراضي عند عدم تحديدها
        """
        request_data = {
            "client": {"name": "Test Customer"},
            "items": [{
                "sku": "TEST-001",
                "qty": 1,
                "unit_cost": 100.0
            }]
            # No currency specified / لم يتم تحديد عملة
        }
        
        response = client.post("/quote", json=request_data)
        assert response.status_code == 200
        
        data = response.json()
        assert data["totals"]["currency"] == "SAR"
    
    def test_currency_uppercase_conversion(self):
        """
        Test that currency is converted to uppercase
        اختبار تحويل العملة إلى أحرف كبيرة
        """
        request_data = {
            "client": {"name": "Test Customer"},
            "currency": "usd",  # lowercase / أحرف صغيرة
            "items": [{
                "sku": "TEST-001",
                "qty": 1,
                "unit_cost": 100.0
            }]
        }
        
        response = client.post("/quote", json=request_data)
        assert response.status_code == 200
        
        data = response.json()
        assert data["totals"]["currency"] == "USD"
    
    def test_rounding_precision(self):
        """
        Test that all monetary values are rounded to 2 decimal places
        اختبار تقريب جميع القيم النقدية إلى منزلتين عشريتين
        """
        request_data = {
            "client": {"name": "Test Customer"},
            "items": [{
                "sku": "TEST-001",
                "qty": 3,
                "unit_cost": 33.333,  # Will create rounding scenarios / سيخلق سيناريوهات تقريب
                "margin_pct": 15.555
            }]
        }
        
        response = client.post("/quote", json=request_data)
        assert response.status_code == 200
        
        data = response.json()
        item = data["items"][0]
        
        # Check that all values have at most 2 decimal places / فحص أن جميع القيم لها منزلتان عشريتان كحد أقصى
        assert len(str(item["unit_cost"]).split('.')[-1]) <= 2
        assert len(str(item["margin_pct"]).split('.')[-1]) <= 2
        assert len(str(item["unit_price_with_margin"]).split('.')[-1]) <= 2
        assert len(str(item["line_subtotal"]).split('.')[-1]) <= 2
        assert len(str(data["totals"]["subtotal"]).split('.')[-1]) <= 2
    
    def test_optional_fields(self):
        """
        Test that optional fields work correctly when omitted or provided
        اختبار أن الحقول الاختيارية تعمل بشكل صحيح عند حذفها أو توفيرها
        """
        # Test with minimal required fields only / اختبار مع الحقول المطلوبة الأدنى فقط
        request_data = {
            "client": {"name": "Minimal Customer"},
            "items": [{
                "sku": "MIN-001",
                "qty": 1,
                "unit_cost": 50.0
            }]
        }
        
        response = client.post("/quote", json=request_data)
        assert response.status_code == 200
        
        data = response.json()
        item = data["items"][0]
        
        # Check default values / فحص القيم الافتراضية
        assert item["description"] is None
        assert item["margin_pct"] == 0.0  # Should use default / يجب أن تستخدم الافتراضي
        assert item["discount_pct"] == 0.0
        assert data["totals"]["currency"] == "SAR"  # Default currency / العملة الافتراضية


class TestHealthEndpoint:
    """Test cases for the /health endpoint / حالات اختبار نقطة النهاية /health"""
    
    def test_health_check(self):
        """
        Test health check endpoint
        اختبار نقطة فحص الحالة الصحية
        """
        response = client.get("/health")
        assert response.status_code == 200
        
        data = response.json()
        assert data["status"] == "healthy"
        assert data["service"] == "quotation-service"
        assert data["version"] == config.APP_VERSION
        assert "llm_mode" in data
        assert "openai_available" in data


class TestStaticContent:
    """Test cases for static content / حالات اختبار المحتوى الثابت"""
    
    def test_root_endpoint(self):
        """
        Test that root endpoint serves HTML content
        اختبار أن النقطة الجذرية تقدم محتوى HTML
        """
        response = client.get("/")
        assert response.status_code == 200
        assert "text/html" in response.headers.get("content-type", "")
        assert "Quotation Service" in response.text or "خدمة التسعير" in response.text


class TestEmailDrafts:
    """Test cases for email draft generation / حالات اختبار إنشاء مسودات البريد الإلكتروني"""
    
    def test_bilingual_email_generation(self):
        """
        Test that both Arabic and English email drafts are generated
        اختبار إنشاء مسودات البريد الإلكتروني باللغتين العربية والإنجليزية
        """
        request_data = {
            "client": {
                "name": "Email Test Customer",
                "email": "test@example.com"
            },
            "items": [{
                "sku": "EMAIL-001",
                "description": "Email Test Product",
                "qty": 2,
                "unit_cost": 75.0,
                "margin_pct": 10.0
            }],
            "notes": "Test notes for email generation",
            "terms": "Custom payment terms"
        }
        
        response = client.post("/quote", json=request_data)
        assert response.status_code == 200
        
        data = response.json()
        
        # Check that both drafts exist / فحص وجود كلتا المسودتين
        assert "ar" in data["drafts"]
        assert "en" in data["drafts"]
        assert isinstance(data["drafts"]["ar"], str)
        assert isinstance(data["drafts"]["en"], str)
        assert len(data["drafts"]["ar"]) > 0
        assert len(data["drafts"]["en"]) > 0
        
        # Check that customer name appears in both drafts / فحص ظهور اسم العميل في كلتا المسودتين
        assert "Email Test Customer" in data["drafts"]["ar"]
        assert "Email Test Customer" in data["drafts"]["en"]
        
        # Check that item information appears / فحص ظهور معلومات العنصر
        assert "EMAIL-001" in data["drafts"]["ar"] or "EMAIL-001" in data["drafts"]["en"]
        
        # Check that total appears / فحص ظهور المجموع
        assert str(data["totals"]["subtotal"]) in data["drafts"]["ar"] or str(data["totals"]["subtotal"]) in data["drafts"]["en"]
    
    def test_email_with_arabic_content(self):
        """
        Test email generation with Arabic content in notes
        اختبار إنشاء البريد مع محتوى عربي في الملاحظات
        """
        request_data = {
            "client": {"name": "Arabic Customer"},
            "items": [{
                "sku": "AR-001",
                "qty": 1,
                "unit_cost": 100.0
            }],
            "notes": "متوافق مع متطلبات ترشيد الطاقة السعودي",
            "delivery_terms": "التسليم خلال أسبوعين من التأكيد"
        }
        
        response = client.post("/quote", json=request_data)
        assert response.status_code == 200
        
        data = response.json()
        
        # Arabic content should appear in drafts / يجب أن يظهر المحتوى العربي في المسودات
        assert "ترشيد" in data["drafts"]["ar"]
        assert "أسبوعين" in data["drafts"]["ar"]


if __name__ == "__main__":
    # Run tests when script is executed directly / تشغيل الاختبارات عند تنفيذ السكريبت مباشرة
    pytest.main([__file__, "-v"])
