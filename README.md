# BentengOS 🛡️

Proyek Tugas Akhir Sistem Operasi: Pembangunan, pengerasan keamanan (*hardening*), otomasi *backup*, dan integrasi asisten AI lokal pada server Linux (Ubuntu 24.04) di Azure Cloud.

## Tim Pengembang & Pembagian Tugas
- **Imelda:** Infrastruktur Azure VM, akses SSH tim, tampilan MOTD, skrip `benteng-status`, manajemen repositori GitHub, dan integrasi akhir.
- **Fatiha:** Integrasi asisten AI (`benteng-ai`) dan penyaring data sensitif.
- **Septyana:** Manajemen hak akses pengguna (`ACL`), layanan web dalam container Docker, otomasi *backup* `rsync` 7 versi (`systemd timer`), skrip pemulihan `benteng-pulihkan`, dan uji performa I/O (`fio`).
- **Farrell:** Pengerasan keamanan (*hardening*) server (Lynis, SSH hardening, firewall UFW, Fail2ban, Auditd, dan `unattended-upgrades`).

## Struktur Repositori
```text
tugas-akhir-SO-bentengOS/
├── .gitignore          # Mengabaikan file sensitif (*.pem, .env, api_key)
├── README.md           # Dokumentasi utama proyek
├── CHANGELOG.md        # Riwayat perubahan dan progres versi
├── setup.sh            # Skrip instalasi otomatis BentengOS
├── scripts/            # Kumpulan skrip masing-masing modul
│   ├── imelda/
│   ├── fatiha/
│   ├── septyana/
│   └── farrell/
├── docker/             # Konfigurasi container web (Dockerfile/compose & HTML)
└── bukti/              # Screenshot bukti pengujian tiap modul
