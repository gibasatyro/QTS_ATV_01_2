from flask import Blueprint, jsonify

main = Blueprint("main", __name__)


@main.route("/status", methods=["GET"])
def health_check():
    return jsonify({"status": "ok"})


@main.route("/alunos", methods=["GET"])
def mostrar_alunos():
    return jsonify({
        "status": "ok",
        "aluno": "Maylon"
                    })
