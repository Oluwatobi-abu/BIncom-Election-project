from flask import Blueprint, render_template, request
from .db import get_connection

main = Blueprint("main", __name__)

# -------------------------
# QUESTION 1
# -------------------------
@main.route("/polling-unit/<int:pu_id>")
def polling_unit_result(pu_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT party_abbreviation, party_score
        FROM announced_pu_results
        WHERE polling_unit_uniqueid = %s
    """, (pu_id,))

    results = cursor.fetchall()
    conn.close()

    return render_template("polling_unit.html",
                           results=results,
                           pu_id=pu_id)


# -------------------------
# QUESTION 2
# -------------------------
@main.route("/lga", methods=["GET", "POST"])
def lga_results():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == "POST":
        lga_id = request.form["lga_id"]

        cursor.execute("""
            SELECT apr.party_abbreviation,
                   SUM(apr.party_score) as total_score
            FROM announced_pu_results apr
            JOIN polling_unit pu
              ON pu.uniqueid = apr.polling_unit_uniqueid
            WHERE pu.lga_id = %s
            GROUP BY apr.party_abbreviation
        """, (lga_id,))

        results = cursor.fetchall()
        conn.close()

        return render_template("lga_result.html",
                               results=results)

    cursor.execute("SELECT lga_id, lga_name FROM lga")
    lgas = cursor.fetchall()
    conn.close()

    return render_template("lga.html", lgas=lgas)


# -------------------------
# QUESTION 3
# -------------------------
@main.route("/add-result", methods=["GET", "POST"])
def add_result():
    if request.method == "POST":
        conn = get_connection()
        cursor = conn.cursor()

        pu_id = request.form["pu_id"]
        parties = request.form.getlist("party")
        scores = request.form.getlist("score")

        for party, score in zip(parties, scores):
            cursor.execute("""
                INSERT INTO announced_pu_results
                (polling_unit_uniqueid, party_abbreviation, party_score)
                VALUES (%s, %s, %s)
            """, (pu_id, party, score))

        conn.commit()
        conn.close()

        return "Results saved successfully"
    print("Results passed to template:", results)
    return render_template("add_result.html")
