# Bug Tracking & Defect Lifecycle Management System

A lightweight REST-based Bug Tracking and Defect Lifecycle Management System built using **Flask** and **SQLite**, designed to demonstrate **QA processes, defect traceability, audit logging, and automated testing**.

This project simulates a real-world bug tracking workflow used by QA teams to log, track, update, and close software defects while maintaining a complete audit trail.

## License
This project is for educational and portfolio purposes.

## Author
Davis Niranjan

---

##  Key Features

- Create, view, update, and delete bug reports
- Severity classification (Low, Medium, High, Critical)
- Defect lifecycle status tracking (Open, In Progress, Fixed, Closed)
- Automatic **audit trail** for status changes
- RESTful API architecture
- SQLite database with enforced foreign key constraints
- Automated test execution using **pytest**
- HTML-based test report generation

---

##  Use Case

This project demonstrates:
- Understanding of **QA defect lifecycle**
- Backend validation and traceability
- Handling of **referential integrity** in databases
- Writing and executing **automated backend tests**
- Debugging real-world issues such as cascading deletes and ORM deprecations

Suitable for:
- QA Engineer
- SDET
- Test Engineer
- Backend Developer (Junior–Mid)

---

##  Tech Stack

| Layer       |  Technology     |
|-------------|-----------------|
| Backend     | Flask (Python)  |
| Database    | SQLite          |
| ORM         | SQLAlchemy      |
| API Style   | REST            |
| Testing     | pytest          |
| Reporting   | pytest-html     |

---

##  Setup & Installation

### Install Dependencies
pip install -r requirements.txt

### Running the Application
python run.py

### The server will start at:
http://127.0.0.1:5000

### Run Tests
python -m pytest --html=reports/pytest_report.html

### Future Enhancements

Role-based access (QA / Developer)

Status transition validation rules

Soft delete for bugs

Swagger / OpenAPI documentation

Docker containerization

CI pipeline using GitHub Actions
