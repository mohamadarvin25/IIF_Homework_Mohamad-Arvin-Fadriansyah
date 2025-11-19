from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

# Contoh data: list of dict, bisa diganti dengan query ke DB
DATA = [
    {"id": i, "name": f"Item {i}", "value": f"Value {i}"}
    for i in range(1, 101)
]

# — Halaman home dengan form paging & tabel —
@app.route("/")
def home():
    html = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Paging Demo</title>
</head>
<body>
  <h2>Paging Server-Side Demo</h2>
  <label>Page: <input id="page" type="number" value="1" min="1"></label>
  <label>Size: <input id="size" type="number" value="10" min="1"></label>
  <button id="loadBtn">Load</button>
  <button id="prevBtn">Prev</button>
  <button id="nextBtn">Next</button>
  <p>Total items: <span id="total"></span> | Total pages: <span id="pages"></span></p>

  <table border="1" cellpadding="4" id="itemsTable">
    <thead>
      <tr><th>ID</th><th>Name</th><th>Value</th></tr>
    </thead>
    <tbody></tbody>
  </table>

  <script>
    let currentPage = 1;
    document.getElementById('loadBtn').onclick = () => loadData();
    document.getElementById('prevBtn').onclick = () => loadData(currentPage - 1);
    document.getElementById('nextBtn').onclick = () => loadData(currentPage + 1);

    async function loadData(page = null) {
      const size = parseInt(document.getElementById('size').value) || 10;
      if (page === null) page = parseInt(document.getElementById('page').value) || 1;
      if (page < 1) return;

      const resp = await fetch(`/items?page=${page}&size=${size}`);
      if (!resp.ok) {
        alert('Error: ' + (await resp.json()).error);
        return;
      }
      const data = await resp.json();
      currentPage = data.page;
      document.getElementById('page').value = data.page;
      document.getElementById('total').innerText = data.total_items;
      document.getElementById('pages').innerText = data.total_pages;

      const tbody = document.querySelector('#itemsTable tbody');
      tbody.innerHTML = '';
      data.items.forEach(it => {
        const row = `<tr>
          <td>${it.id}</td>
          <td>${it.name}</td>
          <td>${it.value}</td>
        </tr>`;
        tbody.insertAdjacentHTML('beforeend', row);
      });
    }

    window.onload = () => loadData();
  </script>
</body>
</html>
"""
    return render_template_string(html)

# — Endpoint JSON untuk paging —
@app.route("/items", methods=["GET"])
def get_items():
    try:
        page = int(request.args.get("page", 1))
        size = int(request.args.get("size", 10))
        assert page > 0 and size > 0
    except (ValueError, AssertionError):
        return jsonify({"error": "Invalid 'page' or 'size' parameter"}), 400

    start = (page - 1) * size
    end   = start + size
    slice_ = DATA[start:end]

    total       = len(DATA)
    total_pages = (total + size - 1) // size

    return jsonify({
        "page":        page,
        "size":        size,
        "total_items": total,
        "total_pages": total_pages,
        "items":       slice_
    })

if __name__ == "__main__":
    app.run(debug=True)
