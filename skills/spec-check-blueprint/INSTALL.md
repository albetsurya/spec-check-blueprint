# Lintas agen: pasang satu skill, gunakan alur yang sama

Paket ini memakai [standar Agent Skills](https://agentskills.io/specification): satu folder `spec-check-blueprint` dengan `SKILL.md` dan referensi. Full dan Lite tetap tersedia. Tidak ada model, plugin, API, atau kode aplikasi yang wajib dipasang untuk membaca skill.

## Agen yang bekerja dari repositori

Salin folder `spec-check-blueprint` lengkap dari arsip repo (jangan hanya menyalin `SKILL.md`). Pilih jalur yang didokumentasikan untuk alat dan konfigurasi yang dipakai. Di bawah ini jalur **relatif terhadap root proyek**; tambahkan `/spec-check-blueprint/` pada akhir jalur.

| Agen | Jalur pemasangan | Referensi |
| --- | --- | --- |
| Codex | `.agents/skills/`; untuk Cloud, sebut jalur file secara eksplisit | [OpenAI](https://learn.chatgpt.com/docs/build-skills) |
| Claude Code | `.claude/skills/` | [Anthropic](https://code.claude.com/docs/en/skills) |
| Gemini CLI | `.agents/skills/` atau `.gemini/skills/` | [Gemini CLI](https://geminicli.com/docs/cli/skills/) |
| GitHub Copilot | `.github/skills/` atau `.agents/skills/` | [GitHub](https://docs.github.com/en/copilot/reference/customization-cheat-sheet) |
| OpenCode | `.opencode/skills/` | [OpenCode](https://opencode.ai/docs/skills/) |

Untuk Cursor, Windsurf, atau agen lain yang bisa membaca checkout tetapi tidak menemukan skill, simpan di jalur repo yang disepakati dan minta agen membaca path-nya langsung. Jika agen mendukung discovery Agent Skills, bisa memakai direktori yang didukung versinya. Jangan menyimpan beberapa versi aktif dari skill yang sama.

Prompt uji: “Baca `<jalur>/spec-check-blueprint/SKILL.md` dan dokumen proyek yang ada. Susun blueprint mode Full dalam bahasa Indonesia. Berhenti di G1, jangan ubah kode atau deploy.” Cek bahwa agen menyebut file yang benar-benar dibaca, membedakan template dari spec yang sudah diisi, dan tidak memberi PASS tanpa bukti.

## Agen chat/web

- **Claude web:** gunakan ZIP **Claude**, dengan satu folder skill di tingkat teratas. Impor dari menu Skills bila tersedia. [Panduan Claude](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills).
- **Gemini Apps:** gunakan ZIP **Gemini**, dengan `SKILL.md` langsung di root ZIP. Impor dari menu Skills bila tersedia. [Panduan Gemini](https://support.google.com/gemini/answer/18977944?hl=en).
- **ChatGPT web atau agen tanpa importer:** ekstrak dan unggah satu file `spec-check-blueprint-handbook.md` dari arsip repo, atau tempel isinya sebagai instruksi. Lampirkan brief, README, dan dokumen yang relevan. Jangan berasumsi agen dapat membaca repo privat atau menjalankan tes. Jangan unggah rahasia.

Prompt chat/web: “Gunakan handbook yang aku lampirkan, mode Full. Berdasarkan file proyek yang benar-benar bisa kamu baca, hasilkan dokumen per nama file. Jika tidak bisa membuat file, beri dokumen sebagai Markdown terpisah. Tandai hal yang belum terbukti dan berhenti untuk review G1.”

Arsip web tidak berisi skrip. Jika agen tidak punya shell, tulis dokumen berdasarkan template, jangan pura-pura menjalankan scaffold. Jika punya shell dan pengguna memang menginginkan skeleton proyek baru, gunakan arsip repo yang berisi scaffold. Tidak ada langkah dalam paket ini yang memberikan otorisasi deploy.

## Handoff lintas agen

Sumber kebenaran tetap dokumen di repo, bukan riwayat chat. Simpan spec, TASKS, STATUS, serta identitas commit dan hasil tes di proyek. Saat pindah agen, beri branch/commit yang sama dan minta baca AGENTS.md serta STATUS terlebih dulu. Batasi ekspor chat ke informasi yang memang boleh dibagikan.
