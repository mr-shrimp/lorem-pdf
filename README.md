# 🟨 Lorem PDF

A high-performance desktop tool for generating large volumes of PDF files with precise total size control.

Built with Python, designed for speed, scalability, and clean user experience.

---

## 🚀 Features

* 📦 Generate PDFs with a **target total size (MB / GB)**
* 🔢 Control the **number of files**
* 🎲 Randomized file sizes within a realistic range
* ⚡ **Multi-threaded generation** for high performance
* 🎨 **Modern UI (black & yellow theme)** using CustomTkinter
* 🧠 **Live preview** of estimated file sizes
* 📊 **Progress tracking + logs**
* 🛑 **Start / Stop control** during generation
* 🆔 Files named using **UUID4**
* 📁 Optional folder overwrite

---

## 🖥️ UI Overview

* **Controls Panel**

  * Set total size (MB / GB)
  * Choose number of files
  * Select quality mode (fast / pretty)
  * Output folder selection

* **Preview Panel**

  * Estimated average file size
  * Min / max range
  * Output location

* **Logs Panel**

  * Real-time generation updates
  * File progress + size
  * Status messages

---

## ⚙️ Installation (Development)

### 1. Clone the repository

```bash
git clone https://github.com/your-username/lorem-pdf.git
cd lorem-pdf
```

### 2. Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
python main.py
```

---

## 📦 Build Executable

Using PyInstaller:

```bash
pyinstaller --noconfirm --onefile --windowed \
--icon=logo.ico \
--add-data="logo.png;." \
--hidden-import=customtkinter \
--hidden-import=lorem_text \
main.py
```

Output:

```
dist/main.exe
```

---

## 🧾 Create Installer (Windows)

Using Inno Setup:

1. Install Inno Setup
2. Create `installer.iss`
3. Compile:

```bash
ISCC.exe installer.iss
```

Output:

```
dist_installer/LoremPDF_Setup.exe
```

---

## 🧠 How It Works

* Uses **ReportLab** to generate PDF content
* Uses **binary padding** to precisely match file size targets
* Distributes total size across files using randomized ranges
* Multi-threaded execution for faster generation
* UI communicates progress and logs in real time

---

## 📁 Project Structure

```
lorem-pdf/
│
├── main.py
├── core/
│   ├── generator.py
│   ├── pdf_builder.py
│   ├── estimator.py
│
├── ui/
│   └── app.py
│
├── utils/
│   └── path.py
│
├── logo.ico
├── logo.png
```

---

## ⚠️ Notes

* File sizes are **accurate due to padding**, not content weight
* "Pretty" mode is slower due to styled PDF rendering
* Large generation jobs (GBs) may take time depending on hardware

---

## 🔮 Future Improvements

* 📊 Accurate **MB/s + ETA tracking**
* ⏸️ Pause / Resume generation
* 💾 Save user presets
* 📦 Support for other file types (ZIP, JSON, images)
* 🔄 Auto-update system

---

## 📜 License

MIT License
