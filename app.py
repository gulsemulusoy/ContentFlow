
import sqlite3
import logging
from flask import Flask, render_template, request, redirect, url_for, flash, current_app

app = Flask(__name__)
app.secret_key = "contentflow-secret-key"
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

DATABASE = "contentflow.db"
app.config["DATABASE"] = DATABASE


def get_db_connection():
    conn = sqlite3.connect(current_app.config["DATABASE"])
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS contents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            platform TEXT NOT NULL,
            publish_date TEXT NOT NULL,
            description TEXT,
            status TEXT NOT NULL DEFAULT 'Taslak'
        )
    """)
    conn.commit()
    conn.close()


@app.route("/")
def index():
    conn = get_db_connection()
    contents = conn.execute(
        "SELECT * FROM contents ORDER BY publish_date ASC"
    ).fetchall()
    conn.close()
    return render_template("index.html", contents=contents)


@app.route("/add", methods=["GET", "POST"])
def add_content():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        platform = request.form.get("platform", "").strip()
        publish_date = request.form.get("publish_date", "").strip()
        description = request.form.get("description", "").strip()

        if not title or not platform or not publish_date:
            flash("Lütfen zorunlu alanları doldurun.")
            return redirect(url_for("add_content"))

        conn = get_db_connection()
        conn.execute("""
            INSERT INTO contents
            (title, platform, publish_date, description, status)
            VALUES (?, ?, ?, ?, 'Taslak')
        """, (title, platform, publish_date, description))
        conn.commit()
        conn.close()
        
        logger.info("Yeni içerik eklendi: %s", title)
        flash("İçerik başarıyla eklendi.")
        return redirect(url_for("index"))

    return render_template("add_content.html")


@app.route("/edit/<int:content_id>", methods=["GET", "POST"])
def edit_content(content_id):
    conn = get_db_connection()
    content = conn.execute(
        "SELECT * FROM contents WHERE id = ?", (content_id,)
    ).fetchone()

    if content is None:
        conn.close()
        return "İçerik bulunamadı.", 404

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        platform = request.form.get("platform", "").strip()
        publish_date = request.form.get("publish_date", "").strip()
        description = request.form.get("description", "").strip()
        status = request.form.get("status", "").strip()

        if not title or not platform or not publish_date:
            conn.close()
            flash("Lütfen zorunlu alanları doldurun.")
            return redirect(url_for("edit_content", content_id=content_id))

        if status not in ["Taslak", "Planlandı", "Yayınlandı"]:
            conn.close()
            return "Geçersiz yayın durumu.", 400

        conn.execute("""
            UPDATE contents
            SET title = ?, platform = ?, publish_date = ?,
                description = ?, status = ?
            WHERE id = ?
        """, (title, platform, publish_date, description, status, content_id))

        conn.commit()
        conn.close()

        logger.info("İçerik güncellendi. ID: %s", content_id)
        flash("İçerik güncellendi.")
        return redirect(url_for("index"))

    conn.close()
    return render_template("edit_content.html", content=content)


@app.route("/delete/<int:content_id>", methods=["POST"])
def delete_content(content_id):
    conn = get_db_connection()
    conn.execute("DELETE FROM contents WHERE id = ?", (content_id,))
    conn.commit()
    conn.close()

    logger.info("İçerik silindi. ID: %s", content_id)
    flash("İçerik silindi.")
    return redirect(url_for("index"))


@app.route("/health")
def health():
    try:
        conn = get_db_connection()
        conn.execute("SELECT 1").fetchone()
        conn.close()

        logger.info("Health check başarılı.")
        return {"status": "healthy"}, 200

    except sqlite3.Error:
        logger.exception("Health check başarısız: Veritabanı bağlantı hatası.")
        return {"status": "unhealthy"}, 503


if __name__ == "__main__":
    with app.app_context():
        init_db()

    app.run(host="0.0.0.0", port=5000, debug=True)