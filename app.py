from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "AWS Purchase Approval Workflow"

@app.route("/submit", methods=["POST"])
def submit_request():
    data = request.json

    employee = data.get("employee")
    item = data.get("item")
    amount = data.get("amount")

    if not employee or not item or amount is None:
        return jsonify({"error": "Missing request details"}), 400

    return jsonify({
        "message": "Purchase request submitted successfully",
        "employee": employee,
        "item": item,
        "amount": amount,
        "status": "Pending Approval"
    }), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
