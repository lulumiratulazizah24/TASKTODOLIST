
from flask import Flask, render_template, request, jsonify
from database import TaskRepository

app = Flask(__name__)

repository = TaskRepository()
repository.initialize_database()


@app.route("/")
def index():
    return render_template("index.html")


# GET: Mengambil semua tugas
@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    try:
        tasks = repository.get_all_tasks()

        return jsonify({
            "success": True,
            "data": [task.to_dict() for task in tasks]
        }), 200

    except Exception:
        app.logger.exception("Gagal mengambil tugas")

        return jsonify({
            "success": False,
            "message": "Terjadi kesalahan pada server"
        }), 500


# POST: Menambahkan tugas
@app.route("/api/tasks", methods=["POST"])
def add_task():
    try:
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                "success": False,
                "message": "Format JSON tidak valid"
            }), 400

        title = data.get("title", "")
        description = data.get("description", "")

        if not isinstance(title, str) or not isinstance(description, str):
            return jsonify({
                "success": False,
                "message": "Judul dan deskripsi harus berupa teks"
            }), 400

        title = title.strip()
        description = description.strip()

        if not title:
            return jsonify({
                "success": False,
                "message": "Judul tugas wajib diisi"
            }), 400

        task_id = repository.add_task(title, description)
        task = repository.get_task_by_id(task_id)

        return jsonify({
            "success": True,
            "message": "Tugas berhasil ditambahkan",
            "data": task.to_dict()
        }), 201

    except Exception:
        app.logger.exception("Gagal menambahkan tugas")

        return jsonify({
            "success": False,
            "message": "Terjadi kesalahan pada server"
        }), 500


# PUT: Mengedit tugas
@app.route("/api/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    try:
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                "success": False,
                "message": "Format JSON tidak valid"
            }), 400

        title = data.get("title", "")
        description = data.get("description", "")

        if not isinstance(title, str) or not isinstance(description, str):
            return jsonify({
                "success": False,
                "message": "Judul dan deskripsi harus berupa teks"
            }), 400

        title = title.strip()
        description = description.strip()

        if not title:
            return jsonify({
                "success": False,
                "message": "Judul tugas wajib diisi"
            }), 400

        updated = repository.update_task(
            task_id, title, description
        )

        if not updated:
            return jsonify({
                "success": False,
                "message": "Tugas tidak ditemukan"
            }), 404

        task = repository.get_task_by_id(task_id)

        return jsonify({
            "success": True,
            "message": "Tugas berhasil diperbarui",
            "data": task.to_dict()
        }), 200

    except Exception:
        app.logger.exception("Gagal mengedit tugas")

        return jsonify({
            "success": False,
            "message": "Terjadi kesalahan pada server"
        }), 500


# PATCH: Mengubah status tugas
@app.route("/api/tasks/<int:task_id>/complete", methods=["PATCH"])
def complete_task(task_id):
    try:
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                "success": False,
                "message": "Format JSON tidak valid"
            }), 400

        status = data.get("is_completed")

        if not isinstance(status, bool):
            return jsonify({
                "success": False,
                "message": "Status harus berupa true atau false"
            }), 400

        updated = repository.complete_task(task_id, status)

        if not updated:
            return jsonify({
                "success": False,
                "message": "Tugas tidak ditemukan"
            }), 404

        return jsonify({
            "success": True,
            "message": "Status tugas berhasil diubah"
        }), 200

    except Exception:
        app.logger.exception("Gagal mengubah status")

        return jsonify({
            "success": False,
            "message": "Terjadi kesalahan pada server"
        }), 500


# DELETE: Menghapus tugas
@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    try:
        deleted = repository.delete_task(task_id)

        if not deleted:
            return jsonify({
                "success": False,
                "message": "Tugas tidak ditemukan"
            }), 404

        return jsonify({
            "success": True,
            "message": "Tugas berhasil dihapus"
        }), 200

    except Exception:
        app.logger.exception("Gagal menghapus tugas")

        return jsonify({
            "success": False,
            "message": "Terjadi kesalahan pada server"
        }), 500


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
