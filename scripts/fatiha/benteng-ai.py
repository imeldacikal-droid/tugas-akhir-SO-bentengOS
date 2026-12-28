#!/usr/bin/env python3
"""
benteng-ai - Asisten AI lokal untuk BentengOS
Mendukung mode: jelaskan, saran, infografik
Dilengkapi data masking dan pencatatan log penggunaan.
Catatan: API Key dibaca dari environment variable OPENROUTER_API_KEY
(jangan pernah menuliskan API Key asli langsung di dalam kode ini).
"""

import os
import re
import sys
import json
import urllib.request
from datetime import datetime
from pathlib import Path

LOG_FILE = Path.home() / ".local" / "state" / "bentengos" / "ai_usage.log"
API_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "openai/gpt-4o-mini"


def mask_sensitive_data(text: str) -> str:
    """Menyamarkan alamat IP dan username pada log sebelum dikirim ke AI."""
    # Samarkan alamat IPv4
    text = re.sub(r"\b\d{1,3}(?:\.\d{1,3}){3}\b", "[IP_DISAMARKAN]", text)
    # Samarkan pola username setelah 'for ' atau 'user '
    text = re.sub(r"\b(for|user)\s+[a-zA-Z0-9._-]+", r"\1 [USER_DISAMARKAN]", text, flags=re.IGNORECASE)
    return text


def log_usage(mode: str, input_chars: int) -> None:
    """Mencatat riwayat penggunaan skrip ke ai_usage.log."""
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{timestamp} | mode={mode} | input_chars={input_chars}\n")


def build_prompt(mode: str, text: str) -> str:
    if mode == "jelaskan":
        return (
            "Jelaskan log keamanan berikut dalam bahasa Indonesia yang mudah dipahami "
            "admin awam. Sertakan apa yang harus dikerjakan admin awam dan ringkasan singkat.\n\n"
            f"Log:\n{text}"
        )
    elif mode == "saran":
        return (
            "Berikan analisis temuan keamanan/Lynis berikut dalam bahasa Indonesia. "
            "Jelaskan artinya, tabel rekomendasi perbaikan, contoh perubahan konfigurasi "
            "(tanpa menjalankan perintah otomatis), dan tips tambahan.\n\n"
            f"Temuan:\n{text}"
        )
    elif mode == "infografik":
        return (
            "Ubah data status server berikut menjadi ringkasan infografik teks dalam "
            "bahasa Indonesia dengan bagian: Judul, Masalah Utama, dan Tiga Manfaat.\n\n"
            f"Data:\n{text}"
        )
    else:
        raise ValueError(f"Mode tidak dikenal: {mode}. Gunakan: jelaskan, saran, atau infografik.")


def call_openrouter(prompt: str) -> str:
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError(
            "Environment variable OPENROUTER_API_KEY belum diatur. "
            "Jalankan: export OPENROUTER_API_KEY='your_api_key_here'"
        )

    payload = json.dumps({
        "model": MODEL,
        "messages": [
            {"role": "system", "content": "Anda adalah asisten keamanan Linux untuk BentengOS."},
            {"role": "user", "content": prompt},
        ],
    }).encode("utf-8")

    req = urllib.request.Request(
        API_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )

    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        return data["choices"][0]["message"]["content"]


def main() -> None:
    if len(sys.argv) < 3:
        print("Penggunaan: benteng-ai <jelaskan|saran|infografik> \"<teks>\"")
        sys.exit(1)

    mode = sys.argv[1].strip().lower()
    raw_input = " ".join(sys.argv[2:]).strip()

    if mode not in {"jelaskan", "saran", "infografik"}:
        print("Error: Mode harus salah satu dari: jelaskan, saran, infografik")
        sys.exit(1)

    masked_input = mask_sensitive_data(raw_input)
    log_usage(mode, len(raw_input))

    prompt = build_prompt(mode, masked_input)
    output = call_openrouter(prompt)
    print(output)


if __name__ == "__main__":
    main()
