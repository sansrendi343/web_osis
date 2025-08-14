<!DOCTYPE html>
<html>
<head>
    <title>Sistem Informasi OSIS</title>
</head>
<body>
    <h1>Daftar Anggota OSIS</h1>
    <a href="{{ url_for('tambah') }}">Tambah Anggota</a>
    <table border="1" cellpadding="5" cellspacing="0">
        <tr>
            <th>ID</th><th>Nama</th><th>Kelas</th><th>Jabatan</th><th>Aksi</th>
        </tr>
        {% for a in anggota %}
        <tr>
            <td>{{ a.id }}</td>
            <td>{{ a.nama }}</td>
            <td>{{ a.kelas }}</td>
            <td>{{ a.jabatan }}</td>
            <td>
                <a href="{{ url_for('edit', id=a.id) }}">Edit</a> | 
                <a href="{{ url_for('hapus', id=a.id) }}" onclick="return confirm('Yakin hapus?')">Hapus</a>
            </td>
        </tr>
        {% endfor %}
        {% if anggota|length == 0 %}
        <tr><td colspan="5">Belum ada data anggota.</td></tr>
        {% endif %}
    </table>
</body>
</html>

