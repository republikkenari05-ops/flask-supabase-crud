import os
from flask import Flask, render_template, request, redirect, url_for, flash
from supabase import create_client, Client
from dotenv import load_dotenv
from config import Config

load_dotenv()

app = Flask(__name__)
app.config.from_object(Config)

# Inisialisasi Supabase Client
SUPABASE_URL = app.config["SUPABASE_URL"]
SUPABASE_KEY = app.config["SUPABASE_KEY"]
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)


# ============ ROUTE: HOME / READ ============
@app.route("/")
def index():
    try:
        response = supabase.table("mahasiswa") \
            .select("*") \
            .order("id", desc=False) \
            .execute()
        data = response.data
    except Exception as e:
        flash(f"Gagal mengambil data: {e}", "danger")
        data = []
    return render_template("index.html", mahasiswa=data, title="Daftar Mahasiswa")


# ============ ROUTE: CREATE ============
@app.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        nama    = request.form.get("nama", "").strip()
        nim     = request.form.get("nim", "").strip()
        jurusan = request.form.get("jurusan", "").strip()
        email   = request.form.get("email", "").strip()

        if not all([nama, nim, jurusan, email]):
            flash("Semua field wajib diisi!", "warning")
            return render_template("create.html", title="Tambah Mahasiswa")

        try:
            supabase.table("mahasiswa").insert({
                "nama": nama,
                "nim": nim,
                "jurusan": jurusan,
                "email": email
            }).execute()
            flash("✅ Data mahasiswa berhasil ditambahkan!", "success")
            return redirect(url_for("index"))
        except Exception as e:
            flash(f"❌ Gagal menambahkan data: {e}", "danger")
            return render_template("create.html", title="Tambah Mahasiswa")

    return render_template("create.html", title="Tambah Mahasiswa")


# ============ ROUTE: UPDATE ============
@app.route("/edit/<int:mahasiswa_id>", methods=["GET", "POST"])
def edit(mahasiswa_id):
    if request.method == "POST":
        nama    = request.form.get("nama", "").strip()
        nim     = request.form.get("nim", "").strip()
        jurusan = request.form.get("jurusan", "").strip()
        email   = request.form.get("email", "").strip()

        if not all([nama, nim, jurusan, email]):
            flash("Semua field wajib diisi!", "warning")
            return redirect(url_for("edit", mahasiswa_id=mahasiswa_id))

        try:
            supabase.table("mahasiswa").update({
                "nama": nama,
                "nim": nim,
                "jurusan": jurusan,
                "email": email
            }).eq("id", mahasiswa_id).execute()
            flash("✅ Data berhasil diperbarui!", "success")
            return redirect(url_for("index"))
        except Exception as e:
            flash(f"❌ Gagal memperbarui data: {e}", "danger")
            return redirect(url_for("edit", mahasiswa_id=mahasiswa_id))

    # GET: ambil data berdasarkan ID
    try:
        response = supabase.table("mahasiswa") \
            .select("*") \
            .eq("id", mahasiswa_id) \
            .execute()
        if not response.data:
            flash("Data tidak ditemukan!", "warning")
            return redirect(url_for("index"))
        mhs = response.data[0]
    except Exception as e:
        flash(f"Gagal mengambil data: {e}", "danger")
        return redirect(url_for("index"))

    return render_template("edit.html", mhs=mhs, title="Edit Mahasiswa")


# ============ ROUTE: DELETE ============
@app.route("/delete/<int:mahasiswa_id>", methods=["POST"])
def delete(mahasiswa_id):
    try:
        supabase.table("mahasiswa") \
            .delete() \
            .eq("id", mahasiswa_id) \
            .execute()
        flash("🗑️ Data berhasil dihapus!", "success")
    except Exception as e:
        flash(f"❌ Gagal menghapus data: {e}", "danger")
    return redirect(url_for("index"))


# ============ ERROR HANDLER ============
@app.errorhandler(404)
def not_found(e):
    return render_template("404.html", title="Halaman Tidak Ditemukan"), 404


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)