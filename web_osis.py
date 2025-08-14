from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Data anggota OSIS disimpan sementara di list
# Format: {"id": int, "nama": str, "kelas": str, "jabatan": str}
anggota_osis = []
next_id = 1

@app.route("/")
def index():
    return render_template("index.html", anggota=anggota_osis)

@app.route("/tambah", methods=["GET", "POST"])
def tambah():
    global next_id
    if request.method == "POST":
        nama = request.form.get("nama")
        kelas = request.form.get("kelas")
        jabatan = request.form.get("jabatan")
        if nama and kelas and jabatan:
            anggota_osis.append({
                "id": next_id,
                "nama": nama,
                "kelas": kelas,
                "jabatan": jabatan
            })
            next_id += 1
            return redirect(url_for("index"))
        else:
            return "Data tidak lengkap", 400
    return render_template("tambah.html")

@app.route("/hapus/<int:id>")
def hapus(id):
    global anggota_osis
    anggota_osis = [a for a in anggota_osis if a["id"] != id]
    return redirect(url_for("index"))

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    anggota = next((a for a in anggota_osis if a["id"] == id), None)
    if not anggota:
        return "Anggota tidak ditemukan", 404
    if request.method == "POST":
        nama = request.form.get("nama")
        kelas = request.form.get("kelas")
        jabatan = request.form.get("jabatan")
        if nama and kelas and jabatan:
            anggota["nama"] = nama
            anggota["kelas"] = kelas
            anggota["jabatan"] = jabatan
            return redirect(url_for("index"))
        else:
            return "Data tidak lengkap", 400
    return render_template("edit.html", anggota=anggota)

if __name__ == "__main__":
    app.run(debug=True)

