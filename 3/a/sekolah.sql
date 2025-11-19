-- 1) Table mahasiswa
CREATE TABLE mahasiswa (
  id        INT           AUTO_INCREMENT PRIMARY KEY,
  name      VARCHAR(70)   NOT NULL,
  gender    VARCHAR(10)   NOT NULL
);

-- 2) Table kelas
CREATE TABLE kelas (
  id        INT           AUTO_INCREMENT PRIMARY KEY,
  name      VARCHAR(70)   NOT NULL,
  jurusan   VARCHAR(50)   NOT NULL
);

-- 3) Pivot table kelas_mahasiswa
CREATE TABLE kelas_mahasiswa (
  id           INT           AUTO_INCREMENT PRIMARY KEY,
  id_mahasiswa INT           NOT NULL,
  id_kelas     INT           NOT NULL,
  FOREIGN KEY (id_mahasiswa) REFERENCES mahasiswa(id)
    ON UPDATE CASCADE ON DELETE CASCADE,
  FOREIGN KEY (id_kelas)       REFERENCES kelas(id)
    ON UPDATE CASCADE ON DELETE CASCADE
);

-- 4) Table mata_pelajaran
CREATE TABLE mata_pelajaran (
  id        INT           AUTO_INCREMENT PRIMARY KEY,
  name      VARCHAR(70)   NOT NULL,
  sks       INT           NOT NULL
);

-- 5) Table nilai_mahasiswa
CREATE TABLE nilai_mahasiswa (
  id               INT             AUTO_INCREMENT PRIMARY KEY,
  id_mahasiswa     INT             NOT NULL,
  id_mata_pelajaran INT            NOT NULL,
  nilai            DECIMAL(5,2)    NOT NULL,
  tahun            INT             NOT NULL,
  semester         INT             NOT NULL,
  FOREIGN KEY (id_mahasiswa)      REFERENCES mahasiswa(id)
    ON UPDATE CASCADE ON DELETE CASCADE,
  FOREIGN KEY (id_mata_pelajaran) REFERENCES mata_pelajaran(id)
    ON UPDATE CASCADE ON DELETE CASCADE
);
