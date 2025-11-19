SELECT
  ROW_NUMBER() OVER (ORDER BY m.id)    AS No,
  LPAD(m.id, 4, '0')                  AS NIM,
  m.name                              AS Name,
  k.name                              AS Kelas,
  mp.name                             AS Pelajaran,
  nm.tahun                            AS Tahun,
  nm.nilai                            AS Nilai
FROM mahasiswa m
JOIN kelas_mahasiswa km  ON km.id_mahasiswa      = m.id
JOIN kelas k            ON k.id                  = km.id_kelas
JOIN nilai_mahasiswa nm ON nm.id_mahasiswa       = m.id
JOIN mata_pelajaran mp  ON mp.id                 = nm.id_mata_pelajaran
ORDER BY m.id;
