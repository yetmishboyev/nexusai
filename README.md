# NexusAI — O'zbekiston AI Biznes Platformasi

> Flask va Anthropic Claude API asosida qurilgan aqlli biznes analitika va maslahat platformasi.

---

## Xususiyatlar

- **Dashboard** — real biznes ma'lumotlari asosida KPI kartalar, daromad grafigi, bozor segmentlari
- **AI Maslahatchi** — Claude AI bilan O'zbek/Rus tilida biznes maslahat chati
- **Moliyaviy Prognoz** — 6 va 12 oylik daromad prognozu, tavsiyalar, xavflar tahlili
- **Analitika** — davr bo'yicha savdo tahlili, CSV eksport, AI strategik tahlil
- **Demo Login** — Gmail manzil orqali kirish

---

## Texnologiyalar

| Stack | Texnologiya |
|-------|-------------|
| Backend | Python 3, Flask |
| AI | Anthropic Claude (`claude-sonnet-4-6`) |
| Frontend | Tailwind CSS, Chart.js, Font Awesome |
| Auth | Flask Session (demo) |

---

## O'rnatish

### 1. Reponi klonlash

```bash
git clone https://github.com/yetmishboyev/nexusai.git
cd nexusai
```

### 2. Virtual muhit va kutubxonalar

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. `.env` fayl yaratish

```bash
cp .env.example .env
```

`.env` faylini oching va o'z API kalitingizni kiriting:

```env
ANTHROPIC_API_KEY=your_anthropic_api_key_here
FLASK_SECRET_KEY=your_secret_key_here
```

> Anthropic API kalitini [console.anthropic.com](https://console.anthropic.com) dan olish mumkin.

### 4. Serverni ishga tushirish

```bash
python3 app.py
```

Brauzerda oching: [http://localhost:8080](http://localhost:8080)

---

## Sahifalar

| URL | Tavsif |
|-----|--------|
| `/` | Bosh sahifa |
| `/login` | Kirish (Gmail email) |
| `/dashboard` | Biznes dashboard |
| `/ai-advisor` | AI maslahatchi chat |
| `/forecast` | Moliyaviy prognoz |
| `/analytics` | Tahlil va statistika |

---

## API Endpointlar

| Method | URL | Tavsif |
|--------|-----|--------|
| POST | `/api/chat` | AI chat xabari |
| POST | `/api/forecast` | Moliyaviy prognoz |
| POST | `/api/save-biz-data` | Biznes ma'lumotlarini saqlash |
| POST | `/api/clear-biz-data` | Ma'lumotlarni tozalash |
| POST | `/api/analytics-data` | Davr bo'yicha analitika |
| POST | `/api/ai-analysis` | AI strategik tahlil |
| GET | `/api/export` | CSV eksport |
| GET | `/api/notifications` | Bildirishnomalar |

---

## Loyiha tuzilmasi

```
nexusai/
├── app.py                  # Flask backend
├── requirements.txt        # Python kutubxonalar
├── .env.example            # Muhit o'zgaruvchilari namunasi
├── static/
│   ├── css/style.css       # Global uslublar
│   └── js/main.js          # JavaScript
└── templates/
    ├── base.html           # Asosiy layout (sidebar)
    ├── index.html          # Bosh sahifa
    ├── login.html          # Kirish sahifasi
    ├── dashboard.html      # Dashboard
    ├── ai_chat.html        # AI maslahatchi
    ├── forecast.html       # Prognoz
    └── analytics.html      # Analitika
```

---

## Ishga tushirish (Production)

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8080 app:app
```

---

## Litsenziya

MIT License — erkin foydalanish va tarqatish mumkin.
