from flask import Flask, render_template, request

app = Flask(__name__)


# =========================
# CROP DATA
# =========================

crops = {
    "Rice": {
        "icon": "🌾",
        "market": "Guntur",
        "price": 2400,
        "previous": 2300,
        "change": "+₹100",
        "arrival": "2,500 Quintals",
        "demand": "Medium",
        "prediction_7": "₹2,450 - ₹2,550",
        "prediction_30": "₹2,500 - ₹2,700",
        "trend": "📈 Likely Increasing",
        "weather": "Low weather impact expected.",
        "recommendation": "WAIT",
        "reason": "Prices are showing a small increasing trend."
    },

    "Chilli": {
        "icon": "🌶️",
        "market": "Guntur",
        "price": 18500,
        "previous": 17800,
        "change": "+₹700",
        "arrival": "1,250 Quintals",
        "demand": "High",
        "prediction_7": "₹18,800 - ₹19,500",
        "prediction_30": "₹19,000 - ₹21,000",
        "trend": "📈 Likely Increasing",
        "weather": "Moderate weather impact expected.",
        "recommendation": "WAIT",
        "reason": "Demand is high and the current price is showing an increasing trend."
    },

    "Tomato": {
        "icon": "🍅",
        "market": "Kurnool",
        "price": 2800,
        "previous": 3000,
        "change": "-₹200",
        "arrival": "1,800 Quintals",
        "demand": "Medium",
        "prediction_7": "₹2,600 - ₹2,850",
        "prediction_30": "₹2,500 - ₹3,000",
        "trend": "📉 Likely Decreasing",
        "weather": "Moderate weather impact expected.",
        "recommendation": "SELL",
        "reason": "Current prices are showing a decreasing trend."
    },

    "Onion": {
        "icon": "🧅",
        "market": "Kurnool",
        "price": 2200,
        "previous": 2200,
        "change": "Stable",
        "arrival": "2,100 Quintals",
        "demand": "Medium",
        "prediction_7": "₹2,150 - ₹2,300",
        "prediction_30": "₹2,200 - ₹2,500",
        "trend": "➡️ Stable",
        "weather": "Low weather impact expected.",
        "recommendation": "WAIT",
        "reason": "The market is currently stable."
    },

    "Maize": {
        "icon": "🌽",
        "market": "Vijayawada",
        "price": 2100,
        "previous": 2020,
        "change": "+₹80",
        "arrival": "2,800 Quintals",
        "demand": "High",
        "prediction_7": "₹2,150 - ₹2,250",
        "prediction_30": "₹2,200 - ₹2,400",
        "trend": "📈 Likely Increasing",
        "weather": "Low weather impact expected.",
        "recommendation": "WAIT",
        "reason": "Demand is strong and prices may increase slightly."
    },

    "Groundnut": {
        "icon": "🥜",
        "market": "Anantapur",
        "price": 6200,
        "previous": 6050,
        "change": "+₹150",
        "arrival": "1,400 Quintals",
        "demand": "High",
        "prediction_7": "₹6,250 - ₹6,400",
        "prediction_30": "₹6,300 - ₹6,700",
        "trend": "📈 Likely Increasing",
        "weather": "Low weather impact expected.",
        "recommendation": "WAIT",
        "reason": "Demand is strong and the current trend is positive."
    }
}


# =========================
# HOME
# =========================

@app.route("/")
def home():
    return render_template("index.html")


# =========================
# MARKET RATES
# =========================

@app.route("/market-rates")
def market_rates():
    return render_template("market_rates.html", crops=crops)


# =========================
# CROP DETAILS
# =========================

@app.route("/crop-details")
def crop_details():

    crop_name = request.args.get("crop", "Chilli")

    crop = crops.get(crop_name)

    if crop is None:
        crop_name = "Chilli"
        crop = crops["Chilli"]

    return render_template(
        "crop_details.html",
        crop_name=crop_name,
        crop=crop
    )


# =========================
# PRICE PREDICTION
# =========================

@app.route("/prediction")
def prediction():
    return render_template(
        "prediction.html",
        crops=crops
    )


# =========================
# WEATHER
# =========================

@app.route("/weather")
def weather():
    return render_template("weather.html")


# =========================
# PROFIT CALCULATOR
# =========================

@app.route("/profit-calculator")
def profit_calculator():
    return render_template(
        "profit_calculator.html",
        crops=crops
    )


# =========================
# SELL CROP
# =========================

@app.route("/sell")
def sell():
    return render_template(
        "sell.html",
        crops=crops
    )


# =========================
# BUYERS
# =========================

@app.route("/buyers")
def buyers():
    return render_template("buyers.html")


if __name__ == "__main__":
    app.run(debug=True)