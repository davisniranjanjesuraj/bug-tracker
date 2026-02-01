from flask import Blueprint, request, jsonify
from .database import db
from .models import Bug, AuditTrail

api = Blueprint("api", __name__)

@api.route("/bugs", methods=["POST"])
def create_bug():
    data = request.json
    bug = Bug(
        title=data["title"],
        description=data["description"],
        severity=data["severity"]
    )
    db.session.add(bug)
    db.session.commit()
    return jsonify({"message": "Bug created", "id": bug.id}), 201


@api.route("/bugs", methods=["GET"])
def get_bugs():
    bugs = Bug.query.all()
    return jsonify([
        {
            "id": b.id,
            "title": b.title,
            "severity": b.severity,
            "status": b.status
        } for b in bugs
    ])


@api.route("/bugs/<int:bug_id>", methods=["PUT"])
def update_bug_status(bug_id):
    bug = db.session.get(Bug, bug_id)
    if not bug:
        return jsonify({"error": "Bug not found"}), 404

    data = request.json

    audit = AuditTrail(
        bug_id=bug.id,
        old_status=bug.status,
        new_status=data["status"]
    )

    bug.status = data["status"]

    db.session.add(audit)
    db.session.commit()

    return jsonify({"message": "Bug status updated"}), 200


@api.route("/bugs/<int:bug_id>", methods=["DELETE"])
def delete_bug(bug_id):
    bug = db.session.get(Bug, bug_id)
    if not bug:
        return jsonify({"error": "Bug not found"}), 404

    db.session.delete(bug)
    db.session.commit()

    return jsonify({"message": "Bug deleted"}), 200
