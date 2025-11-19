# Indonesia Infrastructure Finance Demo Suite

This project contains several standalone Python scripts, Flask web apps, and SQL files, organized by task sections. You can run everything locally without a GitHub repository using a virtual environment.

## 📁 Directory Structure

```
Indonesia Infrastructure Finance/
├── 1
│   ├── a/prime_app.py               # Prime number finder
│   ├── b/segitiga_bintang.py        # Triangle number pattern
│   └── c/swap_xy.py                 # Swap X and Y without extra variable
├── 2
│   ├── a/paging_server.py           # Server-side paging demo
│   ├── b/                           # Cascading dropdown app
│   │   ├── app.py
│   │   └── templates/index.html
│   └── c/                           # CRUD Flask app (Mahasiswa)
│       ├── app.py
│       └── templates/
│           ├── mahasiswa_list.html
│           └── mahasiswa_form.html
└── 3
    ├── a/sekolah.sql                # DDL scripts
    ├── b/insert.sql                 # DML INSERT scripts
    └── c/dml.sql                    # DML SELECT scripts
```

## 🔧 Prerequisites

* Python 3.7+ installed
* `pip` package manager

## 🚀 Setup & Run

1. **Clone or copy** this folder to your machine.

2. **Create a virtual environment** in the project root:

   ```bash
   python -m venv venv
   ```

3. **Activate** the environment:

   * **Windows**:

     ```bat
     venv\Scripts\activate
     ```
   * **macOS / Linux**:

     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**:

   ```bash
   pip install Flask
   pip install SQLAlchemy
   ```

### 1️⃣ Console Scripts (folder `1`)

* **Prime finder**:

  ```bash
  python 1/a/prime_app.py
  ```
* **Triangle pattern**:

  ```bash
  python 1/b/segitiga_bintang.py
  ```
* **Swap X & Y**:

  ```bash
  python 1/c/swap_xy.py
  ```

### 2️⃣ Web Applications (folder `2`)

#### a) Paging Demo

```bash
python 2/a/paging_server.py
```

Open browser: [http://127.0.0.1:5000/](http://127.0.0.1:5000/) to try paging UI.

#### b) Cascading Dropdown

```bash
python 2/b/app.py
```

Open browser: [http://127.0.0.1:5000/](http://127.0.0.1:5000/) for country→province→city dropdown.

#### c) CRUD Mahasiswa App

```bash
python 2/c/app.py
```

Visit [http://127.0.0.1:5000/mahasiswa](http://127.0.0.1:5000/mahasiswa) to list, add, edit, and delete students.

### 3️⃣ SQL Scripts (folder `3`)

> **Note:** The `SOURCE` command works inside the MySQL/MariaDB shell, not in PowerShell.  You have two options:
>
> **Option A: Inside MySQL client shell**
>
> 1. Open your terminal or PowerShell.
> 2. Login to MySQL/MariaDB:
>
>    ```bash
>    mysql -u <username> -p <your_database>
>    ```
> 3. Once in the `mysql>` prompt, run:
>
>    ```sql
>    SOURCE 3/a/sekolah.sql;   -- DDL (create tables)
>    SOURCE 3/b/insert.sql;     -- insert sample data
>    SOURCE 3/c/dml.sql;        -- DML
>    ```
>
> **Option B: Direct from OS shell**
>
> ```bash
> mysql -u <username> -p <your_database> < 3/a/sekolah.sql
> mysql -u <username> -p <your_database> < 3/b/insert.sql
> mysql -u <username> -p <your_database> < 3/c/dml.sql
> ```

## 🔄 Cleanup

When done, **deactivate** the virtual environment:

```bash
deactivate
```

---

Feel free to adjust paths or filenames if you move things around. Happy coding!
