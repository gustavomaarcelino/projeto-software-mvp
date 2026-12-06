
from datetime import date

from flask import (
    Blueprint,
    Response,
    abort,
    redirect,
    render_template,
    request,
    url_for,
)

from app.database import get_db

main = Blueprint("main", __name__)


@main.route("/")
def index() -> str:
    """Display all registered donations."""

    db = get_db()

    donations = db.execute(
        "SELECT * FROM doacoes ORDER BY id DESC"
    ).fetchall()

    return render_template(
        "index.html",
        doacoes=donations,
        hoje=date.today().isoformat(),
    )


@main.route("/cadastrar", methods=["POST"])
def cadastrar() -> Response:
    """Register a new food donation."""

    alimento = request.form.get("alimento", "").strip()
    doador = request.form.get("doador", "").strip()
    validade = request.form.get("validade", "").strip()

    try:
        quantidade = int(request.form.get("quantidade", "0"))
        data_validade = date.fromisoformat(validade)
    except (ValueError, TypeError):
        abort(400, description="Dados inválidos.")

    if not alimento or not doador or quantidade <= 0:
        abort(400, description="Preencha os campos corretamente.")

    if data_validade < date.today():
        abort(400, description="A validade não pode estar no passado.")

    db = get_db()

    db.execute(
        """
        INSERT INTO doacoes
        (alimento, quantidade, validade, doador)
        VALUES (?, ?, ?, ?)
        """,
        (alimento, quantidade, validade, doador),
    )

    db.commit()

    return redirect(url_for("main.index"))


@main.route("/status/<int:doacao_id>", methods=["POST"])
def atualizar_status(doacao_id: int) -> Response:
    """Update a donation status to donated."""

    db = get_db()

    cursor = db.execute(
        """
        UPDATE doacoes
        SET status = 'Doado'
        WHERE id = ? AND status = 'Disponível'
        """,
        (doacao_id,),
    )

    db.commit()

    if cursor.rowcount == 0:
        abort(404)

    return redirect(url_for("main.index"))


@main.route("/excluir/<int:doacao_id>", methods=["POST"])
def excluir(doacao_id: int) -> Response:
    """Delete a donation by its ID."""

    db = get_db()

    cursor = db.execute(
        "DELETE FROM doacoes WHERE id = ?",
        (doacao_id,),
    )

    db.commit()

    if cursor.rowcount == 0:
        abort(404)

    return redirect(url_for("main.index"))
