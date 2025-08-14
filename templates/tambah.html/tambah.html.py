<!DOCTYPE html>
<html>
<head>
    <title>Tambah Anggota OSIS</title>
</head>
<body>
    <h1>Tambah Anggota OSIS</h1>
    <form method="post">
        <label>Nama:</label><br>
        <input type="text" name="nama" required><br><br>
        <label>Kelas:</label><br>
        <input type="text" name="kelas" required><br><br>
        <label>Jabatan:</label><br>
        <input type="text" name="jabatan" required><br><br>
        <button type="submit">Simpan</button>
    </form>
    <br>
    <a href="{{ url_for('index') }}">Kembali</a>
</body>
</html>

