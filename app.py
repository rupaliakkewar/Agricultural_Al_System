import os
import sys
from datetime import datetime

import joblib
import pandas as pd

from flask import Flask, request, jsonify
from flask_cors import CORS

# --------------------------------------------------
# Project path
# --------------------------------------------------

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

sys.path.insert(0, BASE_DIR)

from database import (
    connect_database,
    get_database
)

from config import SECRET_KEY


# --------------------------------------------------
# Flask Application
# --------------------------------------------------

app = Flask(__name__)

app.config["SECRET_KEY"] = SECRET_KEY

CORS(app)


# --------------------------------------------------
# MongoDB Connection
# --------------------------------------------------

connect_database()


# --------------------------------------------------
# Model Paths
# --------------------------------------------------

MODEL_DIR = os.path.join(
    BASE_DIR,
    "trained_models"
)


def load_model(filename):

    path = os.path.join(
        MODEL_DIR,
        filename
    )

    if not os.path.exists(path):

        raise FileNotFoundError(
            f"Model not found: {filename}. "
            "Train the ML models first."
        )

    return joblib.load(path)


# --------------------------------------------------
# Home API
# --------------------------------------------------

@app.route("/", methods=["GET"])
def home():

    return jsonify({

        "message": "Welcome to Smart Agricultural Procurement AI System",

        "status": "Backend Running",

        "project": "Smart Agricultural Procurement & Queue Management System"

    })


# --------------------------------------------------
# Health API
# --------------------------------------------------

@app.route("/api/health", methods=["GET"])
def health():

    return jsonify({

        "status": "Healthy",

        "backend": "Running",

        "timestamp": datetime.now().isoformat()

    })


# --------------------------------------------------
# Database Status
# --------------------------------------------------

@app.route("/api/database-status", methods=["GET"])
def database_status():

    database = get_database()

    if database is None:

        return jsonify({

            "database": "Disconnected"

        }), 503

    return jsonify({

        "database": "Connected",

        "database_name": database.name

    })


# --------------------------------------------------
# Project Information
# --------------------------------------------------

@app.route("/api/project-info", methods=["GET"])
def project_info():

    return jsonify({

        "project_name": "Smart Agricultural Procurement & Queue Management System",

        "technology": {

            "frontend": "React.js",

            "backend": "Python Flask",

            "database": "MongoDB",

            "machine_learning": "Random Forest",

            "optimization": "Google OR-Tools"

        },

        "features": [

            "Farmer Registration",

            "Farmer Booking",

            "Arrival Prediction",

            "Queue Prediction",

            "Capacity Prediction",

            "Smart Farmer Allocation"

        ]

    })


# --------------------------------------------------
# Register Farmer
# --------------------------------------------------

@app.route("/api/farmers", methods=["POST"])
def register_farmer():

    data = request.get_json(silent=True)

    if not data:

        return jsonify({

            "error": "JSON data required"

        }), 400

    required_fields = [
        "farmer_name",
        "village",
        "crop",
        "quantity",
        "mobile"
    ]

    for field in required_fields:

        if field not in data or data[field] in ("", None):

            return jsonify({

                "error": f"{field} is required"

            }), 400

    try:

        quantity = float(data["quantity"])

        if quantity <= 0:
            raise ValueError

    except (ValueError, TypeError):

        return jsonify({

            "error": "Quantity must be a positive number"

        }), 400

    database = get_database()

    if database is None:

        return jsonify({

            "error": "MongoDB is not connected"

        }), 503

    farmer = {

        "farmer_name": str(data["farmer_name"]),

        "village": str(data["village"]),

        "crop": str(data["crop"]),

        "quantity": quantity,

        "mobile": str(data["mobile"]),

        "booking_status": "Registered",

        "created_at": datetime.now()

    }

    result = database.farmers.insert_one(farmer)

    return jsonify({

        "message": "Farmer registered successfully",

        "farmer_id": str(result.inserted_id)

    }), 201


# --------------------------------------------------
# Get All Farmers
# --------------------------------------------------

@app.route("/api/farmers", methods=["GET"])
def get_farmers():

    database = get_database()

    if database is None:

        return jsonify({

            "error": "MongoDB is not connected"

        }), 503

    farmers = list(
        database.farmers.find()
    )

    for farmer in farmers:

        farmer["_id"] = str(farmer["_id"])

        if "created_at" in farmer:

            farmer["created_at"] = (
                farmer["created_at"].isoformat()
            )

    return jsonify({

        "total_farmers": len(farmers),

        "farmers": farmers

    })


# --------------------------------------------------
# AI Prediction API
# --------------------------------------------------

@app.route("/api/predict", methods=["POST"])
def predict():

    data = request.get_json(silent=True)

    if not data:

        return jsonify({

            "error": "Prediction input required"

        }), 400

    try:

        # Load models

        arrival_model = load_model(
            "arrival_model.pkl"
        )

        queue_model = load_model(
            "queue_model.pkl"
        )

        capacity_model = load_model(
            "capacity_model.pkl"
        )

        # ------------------------------------------
        # Arrival Prediction
        # ------------------------------------------

        arrival_input = pd.DataFrame([{

            "village": data.get(
                "village", "Village_A"
            ),

            "crop": data.get(
                "crop", "Wheat"
            ),

            "weather": data.get(
                "weather", "Sunny"
            ),

            "month": int(data.get("month", 11)),

            "day_of_week": int(
                data.get("day_of_week", 2)
            ),

            "lag_1": float(
                data.get("lag_1", 80)
            ),

            "lag_7": float(
                data.get("lag_7", 75)
            ),

            "rolling_mean_7": float(
                data.get("rolling_mean_7", 78)
            )

        }])

        arrival_result = float(
            arrival_model.predict(arrival_input)[0]
        )

        # ------------------------------------------
        # Queue Prediction
        # ------------------------------------------

        queue_input = pd.DataFrame([{

            "crop_quantity": float(
                data.get("crop_quantity", 250)
            ),

            "queue_count": int(
                data.get("queue_count", 50)
            ),

            "active_stations": int(
                data.get("active_stations", 3)
            ),

            "staff_count": int(
                data.get("staff_count", 6)
            ),

            "service_minutes": int(
                data.get("service_minutes", 15)
            )

        }])

        queue_result = float(
            queue_model.predict(queue_input)[0]
        )

        # ------------------------------------------
        # Capacity Prediction
        # ------------------------------------------

        storage_capacity = float(
            data.get("storage_capacity", 1500)
        )

        available_storage = float(
            data.get("available_storage", 700)
        )

        daily_capacity = float(
            data.get("daily_capacity", 300)
        )

        expected_arrivals = float(
            data.get("expected_arrivals", 280)
        )

        if daily_capacity <= 0:
            return jsonify({
                "error": "Daily capacity must be positive"
            }), 400

        capacity_input = pd.DataFrame([{

            "storage_capacity": storage_capacity,

            "available_storage": available_storage,

            "daily_capacity": daily_capacity,

            "expected_arrivals": expected_arrivals,

            "utilization": (
                expected_arrivals / daily_capacity
            )

        }])

        capacity_result = int(
            capacity_model.predict(capacity_input)[0]
        )

        # ------------------------------------------
        # Final Result
        # ------------------------------------------

        return jsonify({

            "success": True,

            "predictions": {

                "predicted_farmer_arrivals": round(
                    arrival_result, 2
                ),

                "predicted_waiting_minutes": round(
                    queue_result, 2
                ),

                "capacity_risk": (
                    "HIGH" if capacity_result == 1
                    else "LOW"
                )

            }

        })

    except Exception as error:

        return jsonify({

            "success": False,

            "error": str(error)

        }), 500


# --------------------------------------------------
# Farmer Allocation API
# --------------------------------------------------

@app.route("/api/allocate", methods=["POST"])
def allocate():

    data = request.get_json(silent=True)

    if not data:

        return jsonify({

            "error": "JSON data required"

        }), 400

    farmers = data.get("farmers", [])

    centers = data.get("centers", [])

    if not farmers or not centers:

        return jsonify({

            "error": "Farmers and centers are required"

        }), 400

    try:

        from ml_engine.optimization import optimize_allocation

        results = optimize_allocation(
            farmers,
            centers
        )

        if not results:

            return jsonify({

                "success": False,

                "message": "No feasible allocation found"

            }), 400

        return jsonify({

            "success": True,

            "allocation": results

        })

    except Exception as error:

        return jsonify({

            "success": False,

            "error": str(error)

        }), 500


# --------------------------------------------------
# Run Application
# --------------------------------------------------

if __name__ == "__main__":

    app.run(

        host="127.0.0.1",

        port=5000,

        debug=True

    )