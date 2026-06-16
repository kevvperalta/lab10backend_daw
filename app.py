from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/api/enrollment-certificate')
def enrollment_certificate():

    data = {
        "count": 2,
        "results": [
            {
                "id": 1,
                "student": {
                    "cui": 20250100,
                    "full_name": "PEREZ LOPEZ, JUAN",
                    "email": "jperez@gmail.com"
                },
                "workload": {
                    "course": {
                        "code": "2502117",
                        "name": "DESARROLLO DE APLICACIONES WEB",
                        "acronym": "DAW",
                        "credits": "4"
                    },
                    "teacher": {
                        "full_name": "ESCOBEDO QUISPE, RICHART"
                    },
                    "group": "A",
                    "laboratory": "Lab01"
                }
            },
            {
                "id": 2,
                "student": {
                    "cui": 20250100,
                    "full_name": "PEREZ LOPEZ, JUAN",
                    "email": "jperez@gmail.com"
                },
                "workload": {
                    "course": {
                        "code": "2502116",
                        "name": "ESTRUCTURA DE DATOS Y ALGORITMOS",
                        "acronym": "EDA",
                        "credits": "4"
                    },
                    "teacher": {
                        "full_name": "CORRALES DELGADO, CARLO"
                    },
                    "group": "A",
                    "laboratory": "Lab01"
                }
            }
        ]
    }

    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)