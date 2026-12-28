# Silabus Python: Awal → Advanced (FDE Track)

**Profil siswa:** sudah bekerja, punya dasar coding, target karier FDE, takut tergantikan AI.
**Alokasi waktu:** 30–45 menit/hari kerja (slot 20:00–00:00 WIB) + deep block 2–3 jam akhir pekan ≈ 6 jam/minggu.
**Estimasi total:** ±28 minggu (±7 bulan) sampai advanced. Bisa lebih cepat kalau test-out berhasil (lihat bawah).

---

## FASE 0 — Setup & Placement Test (1 akhir pekan)

**Tujuan:** environment siap + tahu persis mana yang perlu dilompati.

- [ ] Verifikasi environment: `python --version`, `git --version`, VS Code + ekstensi (Python, Pylance)
- [ ] Git basics: `git config --global user.name/user.email`, create repo, commit, push ke GitHub
- [ ] **Placement test** (lihat bawah) → tandai materi Phase 1 yang bisa di-skip
- [x] Pengingat belajar malam → cron diset 20:00 WIB tiap malam
- [ ] Buat file PROGRESS.md tracking (sudah kusediakan)

**Placement test (kerjakan jujur, 30 menit):**
1. Bisa jelaskan beda list vs tuple vs dict?
2. Bisa tulis fungsi dengan default argument?
3. Bisa baca traceback error dan tahu baris mana yang rusak?
4. Pernah pakai `pip install` dan virtual environment?
5. Bisa tulis loop `for` dengan kondisi `if` di dalamnya?

> Jawaban ya ≥4 → mulai dari Phase 2. Jawaban 2–3 → mulai Phase 1 tapi skip minggu yang dikuasai. Jawaban ≤1 → mulai dari minggu 1.

---

## FASE 1 — Fundamentals (Minggu 1–6)

**Target akhir fase:** bisa menulis program CLI kecil tanpa tutorial.

| Minggu | Topik | Latihan wajib |
|---|---|---|
| 1 | Variables, data types (str, int, float, bool), operators, input/output | 20 soal kecil: konversi tipe, f-string, arithmetic |
| 2 | Control flow: if/elif/else, while, for, break/continue | Number guessing game, FizzBuzz dengan variasi |
| 3 | Collections: list, dict, tuple, set + slicing + list comprehension | Script: hitung frekuensi kata dari teks |
| 4 | Functions: def, arguments, return, scope, lambda, *args/**kwargs | Refactor program minggu 1–3 jadi berbasis fungsi |
| 5 | File I/O (open, with, read/write), error handling (try/except/finally), modules & imports | Todo-list CLI dengan penyimpanan file |
| 6 | **Review + Mini Project #1** | Aplikasi CLI: expense tracker / todo list persisten. Push ke GitHub dengan README |

**Checkpoint fase:** tanpa contoh, tulis program yang: baca input user → simpan ke file → baca lagi → tampilkan. Kalau bisa, lanjut.

---

## FASE 2 — Intermediate Python (Minggu 7–12)

**Target akhir fase:** paham OOP, bisa manage dependencies, bisa test kode.

| Minggu | Topik | Latihan wajib |
|---|---|---|
| 7 | OOP dasar: class, object, attribute, method, `__init__` | Model class: Student/BankAccount dengan validasi |
| 8 | OOP lanjut: inheritance, polymorphism, dunder methods, dataclass, property | Refactor Mini Project #1 pakai class |
| 9 | Virtual environment (venv), pip, requirements.txt, struktur project yang rapi | Setup project template sendiri + push ke GitHub |
| 10 | Data eksternal: JSON, CSV, `requests` (consume REST API) | Script: fetch data dari API publik (cuaca/GitHub) → simpan JSON |
| 11 | Testing dengan pytest, debugging (breakpoint), logging | Tulis 10 test untuk modul minggu 7–8 |
| 12 | **Mini Project #2** | Data pipeline kecil: fetch API → bersihkan → simpan CSV/SQLite → tampilkan ringkasan |

**Checkpoint fase:** project minggu 12 jalan end-to-end, ada test, ada di GitHub dengan README yang menjelaskan cara pakai.

---

## FASE 3 — Data, SQL & Backend (Minggu 13–20)

**Target akhir fase:** bisa bangun API + database + dashboard. Ini fase paling "kerahan kerja" — dekat dengan pekerjaan FDE.

| Minggu | Topik | Latihan wajib |
|---|---|---|
| 13 | SQL dasar: SELECT, WHERE, ORDER BY, LIMIT (pakai SQLite) | 30 soal query di SQLite |
| 14 | SQL lanjut: JOIN, GROUP BY, subquery + sqlite3 Python | Pipeline: data CSV → SQLite → query laporan |
| 15 | HTTP & REST: method, status code, header; bangun API dengan Flask | API CRUD sederhana (todos) |
| 16 | FastAPI + validasi (Pydantic), dokumentasi otomatis | Upgrade API minggu 15 ke FastAPI |
| 17 | pandas: DataFrame, filtering, grouping, merge | Analisis dataset publik (mis. data penjualan) |
| 18 | Visualisasi: matplotlib / Streamlit dashboard | Dashboard kecil dari pipeline minggu 12 |
| 19–20 | **Mini Project #3 = Portfolio Piece #1** | End-to-end: API + database + dashboard. Deploy ke free tier (Railway/Render/Fly.io) |

**Checkpoint fase:** punya 1 portfolio piece yang bisa dibuka orang lain lewat URL. Ini yang ditunjukkan ke HRD/klien.

---

## FASE 4 — Advanced (Minggu 21–28)

**Target akhir fase:** menulis kode yang efisien, concurrency, deploy, dan punya capstone.

| Minggu | Topik | Latihan wajib |
|---|---|---|
| 21 | Decorators, generators, iterators, context manager | tulis custom decorator + generator pipeline |
| 22 | Performance: profiling (cProfile), memoization, struktur data yang tepat | optimasi script yang lambat, ukur before/after |
| 23 | async/await: asyncio, aiohttp, concurrent request | fetch 100 URL paralel, bandingkan dengan sequential |
| 24 | Concurrency: threading vs multiprocessing, kapan pakai apa | eksperimen terdokumentasi |
| 25 | Docker dasar: image, container, docker-compose | containerize Mini Project #3 |
| 26 | Deployment & ops: environment variables, secrets, CI sederhana (GitHub Actions) | auto-test + auto-deploy via Actions |
| 27–28 | **CAPSTONE** | Project end-to-end pilihanmu (idealnya: selesaikan 1 masalah nyata di kantormu) + dokumentasi + demo |

**Checkpoint fase:** capstone dideploy, ada test, ada README arsitektur. Ini bahan utama interview FDE.

---

## TRACK PARALEL — AI-Augmented Engineer (mulai minggu 1, terus sepanjang program)

Ini yang membedakan kamu dari orang yang tergantikan AI:

1. **Aturan 15 menit:** sebelum tanya AI (termasuk aku), coba 15 menit sendiri. Lalu minta **hint**, bukan jawaban.
2. **Baca & kritisi kode AI:** setiap kode yang dihasilkan AI, wajib jelaskan dengan kata-katamu sendiri apa yang dilakukan. Kalau tidak bisa → itu topik belajar berikutnya.
3. **Mulai minggu 10:** pakai AI untuk code review ("cari bug di kode ini"), bukan hanya generate.
4. **Mulai Phase 3:** panggil LLM API (OpenAI/Anthropic) dari kodemu sendiri — pahami cost, latency, rate limit.
5. **Skill FDE yang tidak diajarkan coding bootcamp:** menjelaskan hal teknis ke orang non-teknis, menulis dokumentasi, bertanya requirements dengan benar. Latih setiap minggu saat check-in denganku: *jelaskan 1 konsep minggu ini seolah aku non-teknis.*

---

## Aturan Main (anti motivation blocker)

1. **Ketik sendiri, jangan copy-paste.** Otot comes from mengetik.
2. **Minimum viable day:** hari sibuk = 15 menit saja, tapi jangan putus streak.
3. **Ship tiap minggu,** walau kecil. Push ke GitHub = bukti.
4. **Check-in mingguan** (Minggu malam): laporan ke aku → aku sesuaikan rencana.
5. **Kalau stuck > 30 menit:** tanya AI/hint. Menyerah bukan kegagalan, stuck diam-diam iya.

## Resources

- **Utama:** dokumentasi resmi Python (docs.python.org/tutorial) — selalu versi terbaru
- **Video gratis:** CS50P Harvard (python.dev), Core Python Programming (YouTube), Programiz
- **Latihan:** Exercism (python track, ada mentor), Codewars level 8–7, LeetCode Easy (mulai Phase 3 saja)
- **Buku gratis:** "Automate the Boring Stuff with Python" (buat yang suka praktis)
- **Indonesia (opsional, berbayar):** Dicoding / BuildWithAngga kalau butuh struktur + komunitas lokal

## Cara pakai file ini

1. Centang checkbox di `PROGRESS.md` setiap minggu selesai.
2. Setiap Minggu malam: check-in → aku review & sesuaikan.
3. Jangan lompat fase sebelum checkpoint lulus — ini bukan silabus buat dipajang, tapi buat dieksekusi.