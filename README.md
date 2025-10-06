# Quotation Service / خدمة التسعير

![Python](https://img.shields.io/badge/Python-3.11+-blue?style=for-the-badge&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-green?style=for-the-badge&logo=fastapi)
![Pydantic](https://img.shields.io/badge/Pydantic-v2-red?style=for-the-badge&logo=pydantic)
![Docker](https://img.shields.io/badge/Docker-Ready-blue?style=for-the-badge&logo=docker)

A bilingual (Arabic/English) quotation pricing microservice built with FastAPI that computes line pricing, totals, and generates professional email drafts.

خدمة مايكرو ثنائية اللغة (عربي/إنجليزي) للتسعير مبنية بـ FastAPI تحسب أسعار الخطوط والمجاميع وتولد مسودات بريد إلكتروني احترافية.

## Table of Contents / جدول المحتويات

- [Features / الميزات](#features--الميزات)
- [Video Demo / فيديو توضيحي](#-video-demo--فيديو-توضيحي)
- [Web Interface Preview / معاينة الواجهة](#-web-interface-preview--معاينة-الواجهة)
- [Quick Start / البداية السريعة](#quick-start--البداية-السريعة)
- [API Usage / استخدام API](#api-usage--استخدام-api)
- [API Testing Screenshot / لقطة شاشة اختبار الـ API](#-api-testing-screenshot--لقطة-شاشة-اختبار-الـ-api)
- [Pricing Formula / معادلة التسعير](#pricing-formula--معادلة-التسعير)
- [Configuration / التكوين](#configuration--التكوين)
- [Testing / الاختبار](#testing--الاختبار)
- [Production Deployment / النشر الإنتاجي](#production-deployment--النشر-الإنتاجي)

## Features / الميزات

- ✅ **Pricing Calculations** / حسابات التسعير: Accurate line pricing with margin and discount calculations
- ✅ **Bilingual Email Drafts** / مسودات البريد ثنائية اللغة: Professional Arabic and English email templates
- ✅ **Offline Operation** / التشغيل بدون اتصال: Works 100% offline with mock LLM by default
- ✅ **OpenAI Integration** / تكامل OpenAI: Optional OpenAI-powered email generation
- ✅ **Auto Documentation** / التوثيق التلقائي: Interactive API docs at `/docs` and `/redoc`
- ✅ **Web Interface** / واجهة الويب: Simple HTML UI for testing
- ✅ **Dockerized** / Docker: Ready-to-deploy Docker container
- ✅ **Comprehensive Tests** / اختبارات شاملة: Full pytest test coverage

## 🎥 Video Demo / فيديو توضيحي

Watch a complete 5-minute demonstration of the quotation service in action, showing all features from API testing to bilingual email generation.

شاهد عرضاً توضيحياً كاملاً مدته 5 دقائق لخدمة التسعير أثناء العمل، يعرض جميع الميزات من اختبار الـ API إلى إنشاء البريد الإلكتروني ثنائي اللغة.
![Video Demo](video_for_task2.mp4)


### 🎬 Video Highlights / أبرز نقاط الفيديو:
- **⚡ Quick Setup** / الإعداد السريع: Installation and startup in seconds
- **🧪 API Testing** / اختبار الـ API: Live demonstration of the /quote endpoint  
- **🌍 Bilingual Features** / الميزات ثنائية اللغة: Arabic and English email generation
- **📊 Pricing Calculations** / حسابات التسعير: Real-time mathematical calculations
- **🤖 Mock LLM** / نموذج لغة وهمي: Offline operation demonstration
- **✅ Testing Suite** / مجموعة الاختبارات: Complete pytest verification

## 📸 Web Interface Preview / معاينة الواجهة

The service includes a beautiful, responsive web interface with full bilingual support (Arabic/English) and RTL layout.

تشمل الخدمة واجهة ويب جميلة ومتجاوبة مع دعم كامل ثنائي اللغة (عربي/إنجليزي) وتخطيط RTL.

![Quotation Service Web Interface - Bilingual quotation form with Arabic and English support, showing customer information, quote items, pricing calculations, and email draft generation](Screenshot_of_sample_site.png)

### 🌟 Interface Features / ميزات الواجهة:

- **🎨 Modern Design** / تصميم حديث: Clean gradient background with professional styling
- **🌍 Bilingual Support** / دعم ثنائي اللغة: All labels and text in both Arabic and English
- **📱 Responsive Layout** / تخطيط متجاوب: Works perfectly on desktop, tablet, and mobile
- **➕ Dynamic Items** / عناصر ديناميكية: Add/remove quote items with real-time validation
- **💱 Multi-Currency** / عملات متعددة: Support for SAR, USD, EUR, AED and more
- **📊 Live Calculations** / حسابات مباشرة: Real-time pricing calculations as you type
- **📧 Email Preview** / معاينة البريد: Instant bilingual email draft generation
- **✅ Input Validation** / تحقق الإدخال: Smart form validation with helpful error messages

### 🖥️ Interface Sections / أقسام الواجهة:

1. **Customer Information** / معلومات العميل: Name and email fields
2. **Quote Details** / تفاصيل العرض: Currency selection dropdown
3. **Quote Items** / عناصر العرض: Dynamic item grid with:
   - SKU / رمز المنتج
   - Description / الوصف
   - Quantity / الكمية
   - Unit Cost / تكلفة الوحدة
   - Margin % / الهامش %
   - Discount % / الخصم %
4. **Additional Information** / معلومات إضافية: Notes and payment terms
5. **Quote Results** / نتائج العرض: Detailed breakdown table with totals
6. **Email Drafts** / مسودات البريد: Side-by-side Arabic and English email previews

### 📋 Example Quote Generation / مثال إنشاء عرض سعر:

As shown in the screenshot above, the interface demonstrates:
كما هو موضح في لقطة الشاشة أعلاه، تُظهر الواجهة:

- **Input Form**: Complete bilingual form with customer details and item specifications
- **النموذج**: نموذج ثنائي اللغة كامل مع تفاصيل العميل ومواصفات العناصر

- **Live Results**: Real-time calculation showing **1767.70 SAR** total for the sample quote
- **النتائج المباشرة**: حساب فوري يُظهر **1767.70 ريال سعودي** كإجمالي لعرض السعر النموذجي

- **Bilingual Email Drafts**: Professional email templates generated in both Arabic and English
- **مسودات البريد ثنائية اللغة**: قوالب بريد احترافية مولدة بالعربية والإنجليزية

The interface shows a complete workflow from input to final quote generation, making it perfect for businesses requiring professional quotation services.

تُظهر الواجهة سير عمل كاملاً من الإدخال إلى إنشاء العرض النهائي، مما يجعلها مثالية للشركات التي تحتاج خدمات تسعير احترافية.

## Quick Start / البداية السريعة

### Local Development / التطوير المحلي

1. **Create virtual environment / إنشاء بيئة افتراضية**
   ```bash
   python -m venv .venv
   
   # Windows
   .venv\Scripts\activate
   
   # Linux/Mac
   source .venv/bin/activate
   ```

2. **Install dependencies / تثبيت التبعيات**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application / تشغيل التطبيق**
   ```bash
   uvicorn app.main:app --reload
   ```

4. **Access the application / الوصول للتطبيق**
   - Web UI: http://127.0.0.1:8000
   - API Documentation: http://127.0.0.1:8000/docs
   - Alternative Docs: http://127.0.0.1:8000/redoc

### Docker Deployment / نشر Docker

1. **Build the image / بناء الصورة**
   ```bash
   docker build -t quotation-service .
   ```

2. **Run with default settings (offline mode) / تشغيل بالإعدادات الافتراضية (وضع بدون اتصال)**
   ```bash
   docker run -p 8000:8000 -e USE_MOCK_LLM=true quotation-service
   ```

3. **Run with OpenAI (optional) / تشغيل مع OpenAI (اختياري)**
   ```bash
   docker run -p 8000:8000 \
     -e OPENAI_API_KEY=sk-your-api-key \
     -e USE_MOCK_LLM=false \
     quotation-service
   ```

## API Usage / استخدام API

### POST /quote

Creates a quote with pricing calculations and bilingual email drafts.
إنشاء عرض سعر مع حسابات التسعير ومسودات البريد ثنائية اللغة.

**Request Example / مثال الطلب:**

```json
{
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
```

**Response Example / مثال الاستجابة:**

```json
{
  "items": [
    {
      "sku": "ALR-SL-90W",
      "description": null,
      "qty": 120,
      "unit_cost": 240.0,
      "margin_pct": 22.0,
      "discount_pct": 0.0,
      "unit_price_with_margin": 292.8,
      "line_subtotal": 35136.0
    },
    {
      "sku": "ALR-OBL-12V",
      "description": null,
      "qty": 40,
      "unit_cost": 95.5,
      "margin_pct": 18.0,
      "discount_pct": 0.0,
      "unit_price_with_margin": 112.69,
      "line_subtotal": 4507.6
    }
  ],
  "totals": {
    "subtotal": 39643.6,
    "currency": "SAR"
  },
  "drafts": {
    "ar": "الموضوع: عرض سعر من خدمة التسعير\n\nعزيزي/عزيزتي Gulf Eng.،\n\n...",
    "en": "Subject: Price Quote from Quotation Service\n\nDear Gulf Eng.,\n\n..."
  }
}
```

### GET /health

Health check endpoint for monitoring.
نقطة فحص الحالة الصحية للمراقبة.

```json
{
  "status": "healthy",
  "service": "quotation-service",
  "version": "1.0.0",
  "llm_mode": "mock",
  "openai_available": false
}
```

## 🧪 API Testing Screenshot / لقطة شاشة اختبار الـ API

See the quotation service API in action with a real testing example showing complete request and response flow.

شاهد الـ API لخدمة التسعير أثناء العمل مع مثال اختبار حقيقي يظهر تدفق الطلب والاستجابة الكاملة.

![API Testing Screenshot - Complete demonstration of the quotation service API with request payload, response data, pricing calculations, and bilingual email drafts](Screenshot_of_api_test.png)

### 🔍 Screenshot Details / تفاصيل لقطة الشاشة:
- **📤 Request Payload** / بيانات الطلب: Complete JSON structure with client info and items
- **📥 Response Data** / بيانات الاستجابة: Detailed pricing calculations and totals
- **💰 Pricing Calculations** / حسابات التسعير: Real-time mathematical computations
- **📧 Email Drafts** / مسودات البريد: Generated Arabic and English email templates
- **✅ Validation** / التحقق: Proper data validation and error handling
- **🚀 Performance** / الأداء: Fast response times and efficient processing

## Pricing Formula / معادلة التسعير

```
unit_with_margin = unit_cost × (1 + margin_pct/100)
line_total = qty × unit_with_margin × (1 - discount_pct/100)
```

All monetary values are rounded to 2 decimal places.
جميع القيم النقدية مقربة إلى منزلتين عشريتين.

## Configuration / التكوين

Create a `.env` file based on `.env.example`:

```bash
cp .env.example .env
```

### Environment Variables / متغيرات البيئة

| Variable | Default | Description |
|----------|---------|-------------|
| `USE_MOCK_LLM` | `true` | Use mock LLM (offline) or OpenAI |
| `OPENAI_API_KEY` | - | OpenAI API key (optional) |
| `DEFAULT_CURRENCY` | `SAR` | Default currency for quotes |
| `DEFAULT_MARGIN_PCT` | `0.0` | Default margin percentage |

## Testing / الاختبار

Run the comprehensive test suite:

```bash
# Run all tests / تشغيل جميع الاختبارات
pytest

# Run with verbose output / تشغيل مع إخراج مفصل
pytest -v

# Run specific test file / تشغيل ملف اختبار محدد
pytest tests/test_quote.py -v

# Run with coverage / تشغيل مع تغطية الكود
pytest --cov=app tests/
```

### Test Categories / فئات الاختبارات

- **Basic Math Tests** / اختبارات الرياضيات الأساسية: Pricing calculations without discount
- **Discount Tests** / اختبارات الخصم: Pricing calculations with discount
- **Multiple Items Tests** / اختبارات العناصر المتعددة: Complex scenarios with multiple line items
- **Validation Tests** / اختبارات التحقق: Input validation and error handling
- **Email Draft Tests** / اختبارات مسودات البريد: Bilingual email generation
- **Endpoint Tests** / اختبارات النقاط النهائية: API functionality and responses

## Project Structure / هيكل المشروع

```
quotation-service/
├── app/
│   ├── __init__.py
│   ├── main.py           # FastAPI application / تطبيق FastAPI
│   ├── schemas.py        # Pydantic models / نماذج Pydantic
│   ├── config.py         # Configuration / التكوين
│   ├── llm.py           # LLM integration / تكامل نموذج اللغة
│   └── static/
│       └── index.html    # Web UI / واجهة الويب
├── tests/
│   ├── __init__.py
│   └── test_quote.py     # Test suite / مجموعة الاختبارات
├── requirements.txt      # Python dependencies / تبعيات Python
├── Dockerfile           # Docker configuration / تكوين Docker
├── .env.example         # Environment template / قالب البيئة
└── README.md           # This file / هذا الملف
```

## Advanced Usage / الاستخدام المتقدم

### Custom Currency Support / دعم العملات المخصصة

The service supports any currency code. Common examples:

```json
{
  "currency": "SAR",  // Saudi Riyal / ريال سعودي
  "currency": "USD",  // US Dollar / دولار أمريكي  
  "currency": "EUR",  // Euro / يورو
  "currency": "AED"   // UAE Dirham / درهم إماراتي
}
```

### OpenAI Integration Setup / إعداد تكامل OpenAI

1. Get your OpenAI API key from https://platform.openai.com
2. Set environment variables:
   ```bash
   export OPENAI_API_KEY=sk-your-api-key-here
   export USE_MOCK_LLM=false
   ```
3. Restart the application

The service will automatically fall back to mock mode if OpenAI is unavailable.

### Monitoring and Logging / المراقبة والتسجيل

- Health checks available at `/health`
- Application logs include customer names and totals (no sensitive data)
- Docker health checks configured with 30-second intervals

## Production Deployment / النشر الإنتاجي

### Docker Compose Example / مثال Docker Compose

```yaml
version: '3.8'
services:
  quotation-service:
    build: .
    ports:
      - "8000:8000"
    environment:
      - USE_MOCK_LLM=true
      - DEFAULT_CURRENCY=SAR
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "python", "-c", "import requests; requests.get('http://localhost:8000/health')"]
      interval: 30s
      timeout: 10s
      retries: 3
```

### Security Considerations / اعتبارات الأمان

- ✅ Non-root Docker user
- ✅ Input validation with Pydantic
- ✅ No sensitive data in logs
- ✅ API key security (environment variables only)
- ✅ CORS can be configured if needed

## Troubleshooting / استكشاف الأخطاء وإصلاحها

### Common Issues / المشاكل الشائعة

1. **Port already in use / المنفذ قيد الاستخدام**
   ```bash
   # Change port / تغيير المنفذ
   uvicorn app.main:app --port 8001
   ```

2. **OpenAI API errors / أخطاء OpenAI API**
   - Check your API key validity / تحقق من صحة مفتاح API
   - Verify API credit balance / تحقق من رصيد API
   - Service automatically falls back to mock mode / الخدمة تعود تلقائياً للوضع الوهمي

3. **Import errors / أخطاء الاستيراد**
   ```bash
   # Ensure you're in the correct directory / تأكد من وجودك في المجلد الصحيح
   export PYTHONPATH=/path/to/quotation-service
   ```

## 🚀 Deployment to GitHub / النشر على GitHub

### First-time Setup / الإعداد لأول مرة:

```bash
# Initialize Git repository / تهيئة مستودع Git
git init
git add .
git commit -m "Initial commit: Complete bilingual quotation service

✅ FastAPI microservice with bilingual support (Arabic/English)
✅ Advanced pricing calculations with margin and discount
✅ Beautiful web interface with RTL support  
✅ Mock and OpenAI LLM integration
✅ Comprehensive test suite (17/17 passing)
✅ Docker ready with health checks
✅ Production-ready configuration"

# Add GitHub remote / إضافة المستودع البعيد
git remote add origin https://github.com/yourusername/quotation-service.git
git branch -M main
git push -u origin main
```

### Future Updates / التحديثات المستقبلية:

```bash
git add .
git commit -m "feat: Add new feature description"
git push origin main
```

## Contributing / المساهمة

1. Fork the repository / انسخ المستودع
2. Create a feature branch / أنشئ فرع للميزة
3. Make your changes / قم بالتغييرات
4. Run tests / شغل الاختبارات: `pytest`
5. Submit a pull request / أرسل طلب سحب

## License / الترخيص

This project is licensed under the MIT License.
هذا المشروع مرخص تحت رخصة MIT.

## Support / الدعم

For issues and questions / للمشاكل والأسئلة:
- Create an issue in the repository / أنشئ مشكلة في المستودع  
- Check the health endpoint: `/health`
- Review logs for detailed error messages / راجع السجلات للرسائل التفصيلية للأخطاء

---

**Built with ❤️ using FastAPI, Pydantic, and modern Python practices**

**مبني بـ ❤️ باستخدام FastAPI و Pydantic وممارسات Python الحديثة**
