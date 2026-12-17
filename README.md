# Spec Check Blueprint

**Spesifikasi yang bisa diuji, tahapan yang jelas, dan handoff lintas agen AI.**

Spec Check Blueprint membantu kamu mengubah ide atau repositori yang sudah berjalan menjadi spesifikasi, daftar tugas bertahap, dan kriteria selesai yang bisa diuji. Keputusan proyek disimpan di Git, jadi saat pindah agen atau memulai sesi baru, kamu tidak perlu menjelaskan semuanya dari awal.

[Instalasi](#instalasi) · [Contoh penggunaan](#contoh-penggunaan) · [Keluaran](#keluaran) · [Agen web](#agen-web)

## Instalasi

Dari folder proyek tujuan, jalankan dengan Node.js/npm dan Git:

```bash
npx skills add albetsurya/spec-check-blueprint --skill spec-check-blueprint
```

Pilih agen tujuan di installer. Jika repositori tidak dapat diakses secara publik, terminal perlu kredensial GitHub yang memiliki akses. Untuk melihat skill yang tersedia tanpa memasang:

```bash
npx skills add albetsurya/spec-check-blueprint --list
```

Skill mengikuti standar [Agent Skills](https://agentskills.io/specification). Lihat [panduan lintas agen](skills/spec-check-blueprint/INSTALL.md) untuk Codex, Claude Code, Gemini CLI, GitHub Copilot, OpenCode, dan cara membaca `SKILL.md` secara langsung jika agen tidak menemukan skill secara otomatis. Untuk **Codex Cloud**, commit folder skill ke repo proyek yang akan dikerjakan dan sebutkan jalur `SKILL.md` bila perlu.

## Contoh penggunaan

> Gunakan Spec Check Blueprint dalam mode **Full**. Baca dokumen dan kode yang relevan di repo ini. Susun blueprint dalam bahasa Indonesia, hubungkan setiap kebutuhan wajib ke tes penerimaan, dan tandai keputusan yang belum pasti. Berhenti di G1 untuk review. Jangan ubah kode aplikasi atau deploy.

Untuk melihat bentuk hasilnya, buka [contoh blueprint pengingat janji temu](skills/spec-check-blueprint/examples/appointment-reminders.md).

## Keluaran

| Mode | Cocok untuk | Hasil |
| --- | --- | --- |
| **Lite** | Prototipe atau MVP kecil | 5 template: `AGENTS.md`, PRD, Spec Check, TASKS, dan STATUS. |
| **Full** | Produk yang butuh koordinasi, integrasi, atau persiapan rilis | 15 dokumen inti, 21 playbook peran dan alur kerja, template fase, dan panduan persetujuan serta verifikasi. |

Mode Full mencakup BRD, PRD, spesifikasi perangkat lunak, arsitektur dan desain teknis, ERD, API, UI/UX, pengujian, deployment, operasional, dan pemulihan bencana. Lihat [katalog dokumen](skills/spec-check-blueprint/references/catalog.md). Playbook adalah panduan pembagian tanggung jawab, bukan kewajiban menjalankan 21 agen.

### Lima poin Spec Check

1. **Tujuan:** siapa yang dibantu dan hasil apa yang dibutuhkan.
2. **Batasan:** cakupan, yang tidak dikerjakan, serta bagian yang tidak boleh berubah.
3. **Kasus gagal:** apa yang bisa gagal dan bagaimana pengguna atau sistem memulihkannya.
4. **Contoh input dan output:** satu contoh berhasil dan satu contoh gagal.
5. **Cara mengetes selesai:** langkah uji dan hasil yang bisa diamati.

Alurnya: **discovery → spesifikasi → persetujuan sebelum coding (G1) → implementasi bertahap → persetujuan rilis (G2) → verifikasi setelah rilis (G3)**. Skill tidak menganggap tes lulus tanpa bukti dan tidak memberi izin untuk melakukan deploy. Selengkapnya di [alur kerja](skills/spec-check-blueprint/references/workflow.md) dan [kriteria setiap tahap](skills/spec-check-blueprint/references/gates.md).

## Agen web

| Lingkungan | Paket |
| --- | --- |
| Claude web | [ZIP untuk Claude](downloads/spec-check-blueprint-claude.zip) |
| Gemini Apps | [ZIP untuk Gemini](downloads/spec-check-blueprint-gemini.zip) |
| ChatGPT atau agen tanpa fitur impor skill | [Handbook Markdown](downloads/spec-check-blueprint-handbook.md) |

Jika agen hanya bisa membaca lampiran, sertakan dokumen proyek yang relevan. Jangan sertakan kredensial atau menganggap agen bisa membaca repo privat tanpa akses.

## Pengembangan dan validasi

Dari root repositori ini, jalankan tes scaffold dengan Python 3:

```bash
python3 -m unittest discover -s skills/spec-check-blueprint/scripts -p 'test_*.py'
```

Scaffold opsional hanya untuk direktori baru. Untuk repo yang sudah ada, gunakan struktur dokumen yang berlaku dan tambahkan yang belum tersedia, tanpa menimpa isi yang ada.

Workflow ini terinspirasi oleh [ZeeMaicee/project-blueprint](https://github.com/ZeeMaicee/project-blueprint). Instruksi, template, dan skrip ditulis terpisah.
