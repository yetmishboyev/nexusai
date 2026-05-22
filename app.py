from flask import Flask, render_template, request, jsonify, session, Response, redirect, url_for
from anthropic import Anthropic
from dotenv import load_dotenv
import json
import random
import os
import csv
import io

# .env faylni aniq yo'ldan yuklash
_dir = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(_dir, '.env'))

app = Flask(__name__)
app.secret_key = os.getenv('FLASK_SECRET_KEY', 'nexusai-secret-2024')

client = Anthropic(api_key=os.getenv('ANTHROPIC_API_KEY'))

SYSTEM_PROMPT = """Siz NexusAI platformasining mutaxassis AI biznes maslahatchidasiz.
O'zbekiston iqtisodiyoti, tadbirkorlik, qonunchilik, eksport-import, moliya,
marketing va strategik rejalashtirish bo'yicha chuqur bilimga egasiz.

Qoidalar:
- Javoblar aniq, amaliy va O'zbekiston sharoitiga mos bo'lsin
- So'm (UZS), dollar va euro narxlarini hisobga oling
- O'zbek va rus tillarida muloqot qiling
- Raqamlar va statistikalar keltiring
- Har doim keyingi qadamlarni taklif qiling
- Iqtisodiy sharoitni realdan kelib chiqib baholang"""


def get_dashboard_stats():
    return {
        "total_revenue": random.randint(450_000_000, 650_000_000),
        "monthly_growth": round(random.uniform(8.5, 23.4), 1),
        "active_clients": random.randint(234, 456),
        "ai_queries": random.randint(1200, 3400),
        "forecast_accuracy": round(random.uniform(87.2, 96.8), 1),
        "market_score": random.randint(72, 94),
    }


def get_chart_data():
    months = ["Yan", "Fev", "Mar", "Apr", "May", "Iyn",
              "Iyl", "Avg", "Sen", "Okt", "Noy", "Dek"]
    revenue = []
    expenses = []
    base_r, base_e = 45_000_000, 28_000_000
    for _ in months:
        base_r += random.randint(-3_000_000, 12_000_000)
        base_e += random.randint(-1_000_000, 5_000_000)
        revenue.append(max(base_r, 30_000_000))
        expenses.append(max(base_e, 18_000_000))
    return {"months": months, "revenue": revenue, "expenses": expenses}


def get_market_segments():
    return [
        {"name": "Chakana savdo", "value": 32, "color": "#6366f1"},
        {"name": "IT va xizmatlar", "value": 24, "color": "#8b5cf6"},
        {"name": "Qishloq xo'jaligi", "value": 19, "color": "#a78bfa"},
        {"name": "Qurilish", "value": 15, "color": "#c4b5fd"},
        {"name": "Boshqalar", "value": 10, "color": "#ddd6fe"},
    ]


# ── Routes ─────────────────────────────────────────────────────────────────────

@app.route("/login", methods=["GET"])
def login():
    if session.get('user'):
        return redirect(url_for('dashboard'))
    return render_template("login.html")


@app.route("/login", methods=["POST"])
def login_post():
    email = request.form.get("email", "").strip().lower()
    if not email or "@" not in email:
        return render_template("login.html", error="To'g'ri Gmail manzil kiriting")

    # Ismni email dan olish
    local = email.split("@")[0]
    name = " ".join(p.capitalize() for p in local.replace(".", " ").replace("_", " ").split())

    # Gmail avatar (Google's default avatar service)
    avatar_seed = abs(hash(email)) % 1000
    picture = f"https://ui-avatars.com/api/?name={name.replace(' ','+')}&background=7066f5&color=fff&size=128&bold=true"

    session['user'] = {
        'name': name,
        'email': email,
        'picture': picture,
    }
    return redirect(url_for('dashboard'))


@app.route("/logout")
def logout():
    session.pop('user', None)
    return redirect(url_for('index'))


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/dashboard")
def dashboard():
    biz = session.get('biz_data')
    if not biz:
        return render_template("dashboard.html", has_data=False)

    rev   = biz['monthly_revenue']
    prev  = biz.get('prev_revenue') or int(rev * 0.85)
    exp_p = biz.get('expenses_pct', 60) / 100
    growth = round(((rev - prev) / prev) * 100, 1) if prev else 0

    stats = {
        'total_revenue':     rev,
        'monthly_growth':    growth,
        'active_clients':    biz['clients'],
        'ai_queries':        session.get('ai_queries', 0),
        'forecast_accuracy': 94.2,
        'market_score':      min(95, max(40, int(65 + growth * 0.8))),
        'growth_grade':      'A+' if growth > 20 else 'A' if growth > 12 else 'B+' if growth > 5 else 'B',
    }

    months = ["Yan","Fev","Mar","Apr","May","Iyn","Iyl","Avg","Sen","Okt","Noy","Dek"]
    revenue, expenses = [], []
    base_r = int(prev * 0.85)
    for i in range(12):
        r = int(base_r + (rev - base_r) * (i / 11)) + random.randint(-int(rev * 0.02), int(rev * 0.02))
        e = int(r * exp_p) + random.randint(-int(r * 0.01), int(r * 0.01))
        revenue.append(max(r, int(rev * 0.4)))
        expenses.append(max(e, int(rev * 0.25)))

    chart    = {"months": months, "revenue": revenue, "expenses": expenses}
    segments = get_market_segments()

    return render_template("dashboard.html", has_data=True,
                           stats=stats, chart=chart, segments=segments, biz=biz)


@app.route("/ai-advisor")
def ai_advisor():
    return render_template("ai_chat.html")


@app.route("/analytics")
def analytics():
    chart = get_chart_data()
    segments = get_market_segments()
    return render_template("analytics.html", chart=chart, segments=segments)


@app.route("/forecast")
def forecast():
    return render_template("forecast.html")


# ── API Endpoints ───────────────────────────────────────────────────────────────

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "").strip()
    history = data.get("history", [])

    if not user_message:
        return jsonify({"error": "Xabar bo'sh"}), 400

    messages = history[-10:] + [{"role": "user", "content": user_message}]

    try:
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1500,
            system=SYSTEM_PROMPT,
            messages=messages,
        )
        reply = response.content[0].text
    except Exception as e:
        reply = f"Kechirasiz, hozir texnik nosozlik yuz berdi. Iltimos qayta urinib ko'ring. ({str(e)[:80]})"

    session['ai_queries'] = session.get('ai_queries', 0) + 1
    session.modified = True
    return jsonify({"response": reply})


@app.route("/api/forecast", methods=["POST"])
def api_forecast():
    data = request.get_json()
    biz_type = data.get("business_type", "savdo")
    revenue = int(data.get("current_revenue", 50_000_000))
    employees = int(data.get("employees", 10))
    region = data.get("region", "Toshkent")

    prompt = f"""O'zbekistonda {region} viloyatida joylashgan {biz_type} biznes uchun
    moliyaviy prognoz va strategik tahlil qiling.

    Joriy ko'rsatkichlar:
    - Oylik daromad: {revenue:,} so'm
    - Xodimlar soni: {employees} kishi
    - Hudud: {region}

    FAQAT quyidagi JSON formatida javob bering (boshqa matn yo'q):
    {{
        "prognoz_6_oy": {int(revenue * 1.28)},
        "prognoz_12_oy": {int(revenue * 1.65)},
        "osish_foizi": 28,
        "investitsiya_tavsiyasi": "...",
        "tavsiyalar": ["tavsiya 1", "tavsiya 2", "tavsiya 3", "tavsiya 4"],
        "xavflar": ["xavf 1", "xavf 2", "xavf 3"],
        "imkoniyatlar": ["imkoniyat 1", "imkoniyat 2", "imkoniyat 3"],
        "baho": "A"
    }}"""

    try:
        resp = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=800,
            messages=[{"role": "user", "content": prompt}],
        )
        text = resp.content[0].text.strip()
        start = text.find("{")
        end = text.rfind("}") + 1
        result = json.loads(text[start:end])
    except Exception:
        result = {
            "prognoz_6_oy": int(revenue * 1.28),
            "prognoz_12_oy": int(revenue * 1.65),
            "osish_foizi": 28,
            "investitsiya_tavsiyasi": "Raqamli marketing va onlayn savdo kanallarini kengaytiring",
            "tavsiyalar": [
                "Ijtimoiy tarmoqlar orqali marketing kuchaytiring",
                "Mahsulot/xizmat assortimentini kengaytiring",
                "Mijozlar bazasini CRM tizimi orqali boshqaring",
                "Xodimlar malakasini oshirish dasturini joriy qiling",
            ],
            "xavflar": [
                "Raqiblar soni ortishi",
                "Valyuta kursi o'zgarishi",
                "Soliq siyosati o'zgarishi",
            ],
            "imkoniyatlar": [
                "Eksport bozorlariga chiqish",
                "B2B hamkorlik shartnomalar",
                "Davlat grantlari va subsidiyalari",
            ],
            "baho": "B+",
        }

    return jsonify(result)


@app.route("/api/save-biz-data", methods=["POST"])
def save_biz_data():
    data = request.get_json()
    session['biz_data'] = {
        'business_name': data.get('business_name', 'Mening biznesim'),
        'monthly_revenue': int(data.get('monthly_revenue') or 0),
        'prev_revenue':    int(data.get('prev_revenue')    or 0),
        'clients':         int(data.get('clients')         or 0),
        'expenses_pct':    int(data.get('expenses_pct')    or 60),
    }
    session.modified = True
    return jsonify({'ok': True})


@app.route("/api/clear-biz-data", methods=["POST"])
def clear_biz_data():
    session.pop('biz_data', None)
    session.pop('ai_queries', None)
    session.modified = True
    return jsonify({'ok': True})


@app.route("/api/analytics-data", methods=["POST"])
def api_analytics_data():
    data = request.get_json()
    period = data.get("period", "30 kun")
    multipliers = {"7 kun": 0.23, "30 kun": 1.0, "90 kun": 2.9, "1 yil": 11.8}
    m = multipliers.get(period, 1.0)
    chart = get_chart_data()
    return jsonify({
        "revenue": [int(v * m) for v in chart["revenue"]],
        "expenses": [int(v * m) for v in chart["expenses"]],
        "months": chart["months"],
        "metrics": {
            "total_sales": int(random.randint(120_000_000, 180_000_000) * m),
            "avg_check": random.randint(380_000, 620_000),
            "returning_clients": round(random.uniform(58, 78), 1),
            "conversion": round(random.uniform(3.2, 6.8), 1),
        }
    })


@app.route("/api/ai-analysis", methods=["POST"])
def api_ai_analysis():
    data = request.get_json()
    period = data.get("period", "30 kun")
    total_sales = data.get("total_sales", 500_000_000)
    growth = round(random.uniform(12, 28), 1)

    prompt = f"""O'zbekiston tadbirkorlik bozori tahlili (davr: {period}):
- Jami savdo: {total_sales:,} so'm
- O'sish sur'ati: {growth}%
- Yetakchi segmentlar: Chakana savdo 32%, IT/Digital 24%, Qishloq xo'jaligi 19%

2-3 gapdan iborat strategik tahlil va 3 ta konkret amaliy tavsiya bering.
FAQAT JSON: {{"tahlil": "...", "tavsiyalar": ["...", "...", "..."], "xulosa": "..."}}"""

    try:
        resp = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=500,
            messages=[{"role": "user", "content": prompt}]
        )
        text = resp.content[0].text.strip()
        s = text.find("{"); e = text.rfind("}") + 1
        result = json.loads(text[s:e])
    except Exception:
        result = {
            "tahlil": "Joriy davr savdo ko'rsatkichlari barqaror o'sish tendensiyasini ko'rsatmoqda. IT va chakana savdo segmentlari eng yuqori rentabellik bilan ajralib turadi.",
            "tavsiyalar": [
                "Onlayn savdo kanallarini kengaytiring — raqamli iste'molchilar ulushi tez o'smoqda",
                "Samarqand va Buxoro viloyatlarida bozor ulushini oshirish uchun hamkorlik tarmog'ini rivojlantiring",
                "Mijozlarni saqlab qolish dasturlari joriy qiling (loyallik ballar, cashback)"
            ],
            "xulosa": "Biznes sog'lom o'sish traektoriyasida, kengayish uchun real imkoniyatlar mavjud."
        }
    return jsonify(result)


@app.route("/api/export")
def api_export():
    chart = get_chart_data()
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(["Oy", "Daromad (so'm)", "Xarajat (so'm)", "Foyda (so'm)"])
    for i, month in enumerate(chart["months"]):
        r, e = chart["revenue"][i], chart["expenses"][i]
        writer.writerow([month, r, e, r - e])
    out.seek(0)
    return Response(
        "﻿" + out.getvalue(),
        mimetype="text/csv; charset=utf-8",
        headers={"Content-Disposition": "attachment; filename=nexusai-analytics.csv"}
    )


@app.route("/api/notifications")
def api_notifications():
    return jsonify([
        {"icon": "chart-line", "color": "emerald", "title": "Savdo o'sdi", "desc": "+18.4% o'sish aniqlandi", "time": "2 daqiqa oldin", "unread": True},
        {"icon": "robot", "color": "primary", "title": "AI Prognoz yangilandi", "desc": "6 oylik prognoz tayyor", "time": "15 daqiqa oldin", "unread": True},
        {"icon": "triangle-exclamation", "color": "amber", "title": "Xavf aniqlandi", "desc": "Raqobat faolligi oshgan", "time": "1 soat oldin", "unread": False},
        {"icon": "users", "color": "blue", "title": "3 ta yangi mijoz", "desc": "Toshkent va Samarqanddan", "time": "3 soat oldin", "unread": False},
    ])


if __name__ == "__main__":
    app.run(debug=True, port=8080)
