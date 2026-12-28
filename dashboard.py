from flask import Flask, jsonify, render_template

import config
import storage


def create_app(db_path=None):
    app = Flask(__name__)
    path = db_path or config.DB_PATH

    @app.get("/")
    def index():
        conn = storage.connect(path)
        failures = storage.recent_failures(conn)
        total = storage.total_failures(conn)
        conn.close()
        return render_template("index.html", failures=failures, total=total)

    @app.get("/health")
    def health():
        return jsonify(status="ok")

    return app


if __name__ == "__main__":
    create_app().run(host="0.0.0.0", port=5000)