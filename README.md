# Spec Check Blueprint

Skill lintas agen untuk menyusun spesifikasi proyek yang bisa dieksekusi dan diuji. Mode Full memuat 15 dokumen inti, 21 playbook agen, tahapan implementasi, serta persetujuan sebelum coding dan rilis. Mode Lite cukup untuk MVP kecil.

## Install

Jalankan dari folder proyek tujuan dengan Node.js/npm, Git, dan akses SSH GitHub ke repo privat ini:

```bash
npx skills add git@github.com:albetsurya/spec-check-blueprint.git --skill spec-check-blueprint
```

Installer akan meminta pilihan agen. Untuk melihat skill tanpa memasangnya, gunakan perintah yang sama dengan `--list`. Jika Git menggunakan HTTPS dengan kredensial yang memiliki akses, ganti sumber SSH dengan `https://github.com/albetsurya/spec-check-blueprint.git`. Login browser saja tidak memberi akses Git pada terminal. Jangan taruh token dalam command atau URL.

Installer: [npx skills](https://github.com/vercel-labs/skills/blob/main/docs/commands.md). Skill mengikuti [Agent Skills](https://agentskills.io/specification). Untuk Codex Cloud, commit folder skill hasil pemasangan ke repo proyek tujuan; pada task baru, sebut jalur `SKILL.md` secara eksplisit bila tidak ditemukan otomatis.

## Cara pakai

> Gunakan Spec Check Blueprint. Audit repo ini, susun dokumen mode Full dalam bahasa Indonesia, dan berhenti di G1 untuk review. Jangan ubah kode aplikasi atau deploy.

- [Cara pasang lintas agen](skills/spec-check-blueprint/INSTALL.md)
- [Claude web ZIP](downloads/spec-check-blueprint-claude.zip)
- [Gemini Apps ZIP](downloads/spec-check-blueprint-gemini.zip)
- [Handbook Markdown](downloads/spec-check-blueprint-handbook.md) untuk agen tanpa impor skill
- [SKILL.md](skills/spec-check-blueprint/SKILL.md)

Skill tidak memasang dependensi aplikasi, tidak otomatis membuat perubahan produksi, dan tidak menganggap tes lulus tanpa bukti. Scaffold opsional membutuhkan Python 3 dan menolak menimpa folder yang sudah ada.

## Validasi

```bash
python3 -m unittest discover -s skills/spec-check-blueprint/scripts -p 'test_*.py'
```

Inspirasi alur: [ZeeMaicee/project-blueprint](https://github.com/ZeeMaicee/project-blueprint). Paket ini memakai instruksi, template, dan skrip yang ditulis terpisah.
