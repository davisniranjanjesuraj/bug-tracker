from datetime import datetime
from .database import db

class Bug(db.Model):
    __tablename__ = "bugs"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    severity = db.Column(db.String(50), nullable=False)
    status = db.Column(db.String(50), default="Open")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    audits = db.relationship(
        "AuditTrail",
        backref="bug",
        cascade="all, delete-orphan",   # 🔥 KEY FIX
        passive_deletes=True
    )


class AuditTrail(db.Model):
    __tablename__ = "audit_trail"

    id = db.Column(db.Integer, primary_key=True)
    bug_id = db.Column(
        db.Integer,
        db.ForeignKey("bugs.id", ondelete="CASCADE"),  # 🔥 KEY FIX
        nullable=False
    )
    old_status = db.Column(db.String(50))
    new_status = db.Column(db.String(50))
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
