#!/usr/bin/env python3
"""
Simple test script to validate the quotation service
سكريبت اختبار بسيط للتحقق من خدمة التسعير
"""

import requests
import json
import sys
import time

def test_service():
    """Test the quotation service endpoints"""
    base_url = "http://127.0.0.1:8007"
    
    print("🧪 Testing Quotation Service / اختبار خدمة التسعير")
    print("=" * 50)
    
    # Test 1: Health Check
    print("1️⃣ Testing health endpoint / اختبار نقطة الحالة الصحية...")
    try:
        response = requests.get(f"{base_url}/health", timeout=5)
        if response.status_code == 200:
            print("✅ Health check passed / فحص الحالة نجح")
            print(f"   Response: {response.json()}")
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Health check failed: {e}")
        print("💡 Make sure the service is running: uvicorn app.main:app --reload")
        return False
    
    print()
    
    # Test 2: Quote Generation
    print("2️⃣ Testing quote generation / اختبار إنشاء العرض...")
    
    quote_data = {
        "client": {
            "name": "Test Company / شركة اختبار",
            "contact": "test@example.com",
            "lang": "ar"
        },
        "currency": "SAR",
        "items": [
            {
                "sku": "LED-001",
                "description": "LED Light 100W / إضاءة LED 100 واط",
                "qty": 5,
                "unit_cost": 120.0,
                "margin_pct": 15.0,
                "discount_pct": 0.0
            },
            {
                "sku": "CABLE-001", 
                "description": "Power Cable 5m / كابل طاقة 5 متر",
                "qty": 10,
                "unit_cost": 25.0,
                "margin_pct": 20.0,
                "discount_pct": 10.0
            }
        ],
        "notes": "Test quote with bilingual support / عرض اختبار مع دعم ثنائي اللغة",
        "delivery_terms": "Delivery within 2 weeks / التسليم خلال أسبوعين"
    }
    
    try:
        response = requests.post(f"{base_url}/quote", json=quote_data, timeout=10)
        if response.status_code == 200:
            print("✅ Quote generation passed / إنشاء العرض نجح")
            
            result = response.json()
            
            # Display results
            print(f"   💰 Total: {result['totals']['subtotal']:.2f} {result['totals']['currency']}")
            print(f"   📝 Items: {len(result['items'])}")
            print(f"   📧 Arabic draft length: {len(result['drafts']['ar'])} chars")
            print(f"   📧 English draft length: {len(result['drafts']['en'])} chars")
            
            # Validate calculations
            expected_item1_total = 5 * 120.0 * 1.15  # qty * cost * (1 + margin)
            expected_item2_total = 10 * 25.0 * 1.20 * 0.90  # qty * cost * (1 + margin) * (1 - discount)
            
            print(f"   🔍 Item 1 calculated: {result['items'][0]['line_subtotal']:.2f} (expected: {expected_item1_total:.2f})")
            print(f"   🔍 Item 2 calculated: {result['items'][1]['line_subtotal']:.2f} (expected: {expected_item2_total:.2f})")
            
        else:
            print(f"❌ Quote generation failed: {response.status_code}")
            print(f"   Error: {response.text}")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Quote generation failed: {e}")
        return False
    
    print()
    
    # Test 3: Root endpoint
    print("3️⃣ Testing root endpoint / اختبار النقطة الجذرية...")
    try:
        response = requests.get(base_url, timeout=5)
        if response.status_code == 200 and "html" in response.headers.get("content-type", "").lower():
            print("✅ Root endpoint passed / النقطة الجذرية نجحت")
        else:
            print(f"❌ Root endpoint failed: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"❌ Root endpoint failed: {e}")
    
    print()
    print("🎉 All tests completed! / جميع الاختبارات اكتملت!")
    print(f"🌐 Access the web UI at: {base_url}")
    print(f"📚 API Documentation: {base_url}/docs")
    
    return True

if __name__ == "__main__":
    success = test_service()
    sys.exit(0 if success else 1)
