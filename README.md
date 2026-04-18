# Car Engine Diagnostic Expert System

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![Framework](https://img.shields.io/badge/framework-Flask-lightgrey.svg)](https://flask.palletsprojects.com/)
[![UI Library](https://img.shields.io/badge/ui-Bootstrap%205-purple.svg)](https://getbootstrap.com/)
[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](https://github.com/Maulanara96/expert-system-fuzzy/graphs/commit-activity)

## 📌 Executive Summary
**Car Engine Diagnostic Expert System** adalah sebuah sistem pakar berbasis web yang dirancang untuk menganalisis dan mendiagnosis tingkat risiko kerusakan pada mesin kendaraan secara *real-time*. Sistem ini mengimplementasikan metode pengambilan keputusan **Logika Fuzzy Mamdani** untuk memproses data parameter mesin (Suhu dan RPM) menjadi output diagnostik yang akurat, terukur, dan *actionable*.

Proyek ini dikembangkan dengan fokus pada akurasi algoritma, skalabilitas *backend*, serta *User Experience* (UX) yang responsif dan intuitif.

## 🚀 Key Features & Value Proposition
* **Real-Time Diagnostic Analytics:** Memproses parameter input pengguna secara instan untuk menghasilkan skor risiko dan status kondisi mesin (Aman, Waspada, Bahaya).
* **Fuzzy Logic Visualization:** Mengintegrasikan representasi visual dari perhitungan *Fuzzy Logic* secara otomatis pada setiap sesi diagnosa untuk transparansi pemrosesan data.
* **Actionable Maintenance Insights:** Menyediakan rekomendasi perbaikan dan perawatan preventif berdasarkan hasil komputasi sistem.
* **Adaptive User Interface:** Antarmuka modern yang sepenuhnya responsif dengan dukungan fitur *Dark/Light Mode* untuk optimalisasi visibilitas.

## 🛠️ System Architecture & Technology Stack
Sistem ini dibangun menggunakan arsitektur monolitik ringan dengan pemisahan komputasi logika dan presentasi antarmuka:
* **Backend Framework:** Python (Flask)
* **Algorithmic Engine:** `scikit-fuzzy` (Fuzzy Inference System), `NumPy`, `SciPy`
* **Data Visualization:** `Matplotlib` (Dynamic Plot Generation)
* **Frontend Presentation:** HTML5, CSS3, Vanilla JavaScript, Bootstrap 5.3
* **Production Server (Target):** Gunicorn (WSGI)

## 💻 Local Environment Setup
Untuk menjalankan aplikasi ini di lingkungan pengembangan lokal (*local environment*), ikuti instruksi berikut:

1. **Clone the Repository**
   ```bash
   git clone [https://github.com/Maulanara96/expert-system-fuzzy.git](https://github.com/Maulanara96/expert-system-fuzzy.git)
   cd expert-system-fuzzy