import threading
from time import time
import customtkinter as ctk
from tkinter import filedialog

from core.generator import generate_pdfs
from core.estimator import estimate


# ----------------------------
# THEME
# ----------------------------
YELLOW = "#FFD60A"
YELLOW_HOVER = "#FFC300"
BG = "#0B0B0B"
CARD = "#161616"
INPUT = "#2A2A2A"
MUTED = "#888888"


# ----------------------------
# HELPERS
# ----------------------------
def create_dropdown(parent, values, default):
    dropdown = ctk.CTkOptionMenu(
        parent,
        values=values,
        fg_color=INPUT,
        button_color=YELLOW,
        button_hover_color=YELLOW_HOVER,
        text_color="white",
        dropdown_fg_color="#1A1A1A",
        dropdown_text_color="white",
    )
    dropdown.set(default)
    return dropdown


def write_readonly(textbox, message):
    textbox.configure(state="normal")
    textbox.insert("end", message)
    textbox.see("end")
    textbox.configure(state="disabled")


def label(parent, text, size=12, color="white", bold=False):
    return ctk.CTkLabel(
        parent,
        text=text,
        text_color=color,
        font=("Arial", size, "bold" if bold else "normal"),
    )


# ----------------------------
# APP
# ----------------------------
class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Lorem PDF")
        self.geometry("1100x760")
        self.configure(fg_color=BG)

        self.stop_event = threading.Event()
        self.output_path = ""
        self.start_time = None

        self.build_layout()

    # =========================
    # LAYOUT
    # =========================
    def build_layout(self):

        self.grid_columnconfigure((0, 1), weight=1)
        self.grid_rowconfigure(2, weight=1)

        # HEADER
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(10, 5))

        label(header, "Lorem PDF", 22, YELLOW, True).pack(anchor="w", padx=20)
        label(
            header, "Generate bulk PDF files with controlled total size", 12, MUTED
        ).pack(anchor="w", padx=20)

        self.build_controls()
        self.build_preview()
        self.build_logs()

    # =========================
    # CONTROLS
    # =========================
    def build_controls(self):

        frame = self.card("⚙️ Controls", "Configure how your PDFs will be generated")
        frame.grid(row=1, column=0, sticky="nsew", padx=15, pady=10)

        inner = ctk.CTkFrame(frame, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=15, pady=15)

        # SIZE
        label(inner, "Total Size", 13, YELLOW, True).pack(anchor="w")
        label(inner, "Total combined size of all generated PDFs", 11, MUTED).pack(
            anchor="w", pady=(0, 5)
        )

        size_row = ctk.CTkFrame(inner, fg_color="transparent")
        size_row.pack(fill="x", pady=(0, 10))

        size_row.grid_columnconfigure(0, weight=3)
        size_row.grid_columnconfigure(1, weight=1)

        self.size_entry = ctk.CTkEntry(size_row, placeholder_text="e.g. 500")
        self.size_entry.grid(row=0, column=0, sticky="ew", padx=(0, 5))

        self.unit = create_dropdown(size_row, ["MB", "GB"], "MB")
        self.unit.grid(row=0, column=1, sticky="ew")

        # FILE COUNT
        label(inner, "Number of Files", 13, YELLOW, True).pack(anchor="w")
        label(inner, "How many PDFs to generate", 11, MUTED).pack(
            anchor="w", pady=(0, 5)
        )

        self.file_count = ctk.CTkEntry(inner, placeholder_text="e.g. 100")
        self.file_count.pack(fill="x", pady=(0, 10))

        # QUALITY
        label(inner, "Quality Mode", 13, YELLOW, True).pack(anchor="w")
        label(inner, "Fast = speed | Pretty = styled PDFs", 11, MUTED).pack(
            anchor="w", pady=(0, 5)
        )

        self.quality = create_dropdown(inner, ["fast", "pretty"], "fast")
        self.quality.pack(pady=(0, 10))

        # FOLDER
        label(inner, "Output Folder", 13, YELLOW, True).pack(anchor="w")
        label(inner, "Where generated PDFs will be saved", 11, MUTED).pack(
            anchor="w", pady=(0, 5)
        )

        ctk.CTkButton(
            inner,
            text="📁 Select Folder",
            fg_color=YELLOW,
            hover_color=YELLOW_HOVER,
            text_color="black",
            command=self.select_folder,
        ).pack(pady=(0, 15))

        # BUTTONS
        self.start_btn = ctk.CTkButton(
            inner,
            text="🚀 Start Generation",
            fg_color=YELLOW,
            hover_color=YELLOW_HOVER,
            text_color="black",
            height=42,
            command=self.start,
        )
        self.start_btn.pack(fill="x", pady=(5, 5))

        self.stop_btn = ctk.CTkButton(
            inner,
            text="🛑 Stop",
            fg_color="#FF3B30",
            hover_color="#FF453A",
            text_color="white",
            height=42,
            state="disabled",
            command=self.stop,
        )
        self.stop_btn.pack(fill="x")

        # BIND
        self.size_entry.bind("<KeyRelease>", lambda e: self.update_preview())
        self.file_count.bind("<KeyRelease>", lambda e: self.update_preview())
        self.unit.configure(command=lambda _: self.update_preview())

    # =========================
    # PREVIEW
    # =========================
    def build_preview(self):

        frame = self.card(
            "📊 Preview & Metrics", "Estimated output before generation starts"
        )
        frame.grid(row=1, column=1, sticky="nsew", padx=15, pady=10)

        inner = ctk.CTkFrame(frame, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=15, pady=15)

        self.preview = ctk.CTkTextbox(inner, height=140)
        self.preview.pack(fill="x")
        self.preview.configure(state="disabled")

        self.progress = ctk.CTkProgressBar(inner, progress_color=YELLOW)
        self.progress.pack(fill="x", pady=12)

        self.stats = label(inner, "Speed: 0 MB/s | ETA: --", 11, MUTED)
        self.stats.pack()

    # =========================
    # LOGS
    # =========================
    def build_logs(self):

        frame = self.card("📜 Logs", "Live output of generation process")
        frame.grid(row=2, column=0, columnspan=2, sticky="nsew", padx=15, pady=10)

        inner = ctk.CTkFrame(frame, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=15, pady=15)

        self.log_box = ctk.CTkTextbox(inner)
        self.log_box.pack(fill="both", expand=True)
        self.log_box.configure(state="disabled")

    # =========================
    # CARD
    # =========================
    def card(self, title, description):
        frame = ctk.CTkFrame(self, fg_color=CARD, corner_radius=12)

        label(frame, title, 14, YELLOW, True).pack(anchor="w", padx=15, pady=(10, 0))
        label(frame, description, 11, MUTED).pack(anchor="w", padx=15, pady=(0, 10))

        return frame

    # =========================
    # ACTIONS
    # =========================
    def start(self):
        try:
            size = float(self.size_entry.get())
            files = int(self.file_count.get())
            unit = self.unit.get()

            if not self.output_path:
                self.log("❌ Select folder first")
                return

            total_bytes = int(size * (1024**2 if unit == "MB" else 1024**3))

            self.stop_event.clear()
            self.start_time = time()

            self.start_btn.configure(state="disabled")
            self.stop_btn.configure(state="normal")

            self.log("🚀 Starting generation...\n")

            threading.Thread(
                target=self.run, args=(total_bytes, files), daemon=True
            ).start()

        except Exception as e:
            self.log(f"❌ {e}")

    def stop(self):
        self.stop_event.set()
        self.log("🛑 Stopping...")

    def run(self, total_bytes, files):

        total = generate_pdfs(
            total_bytes,
            files,
            self.output_path,
            True,
            self.log,
            self.update_progress,
            self.quality.get(),
            self.stop_event,
        )

        self.start_btn.configure(state="normal")
        self.stop_btn.configure(state="disabled")

        self.log(f"\n🎉 Done: {total / (1024 * 1024):.2f} MB")

    # =========================
    # HELPERS
    # =========================
    def select_folder(self):
        self.output_path = filedialog.askdirectory()
        self.log(f"📁 {self.output_path}")

    def log(self, msg):
        write_readonly(self.log_box, msg + "\n")

    def update_progress(self, value):
        self.progress.set(value)

        if self.start_time:
            elapsed = time() - self.start_time
            percent = value * 100

            self.stats.configure(
                text=f"Progress: {percent:.1f}% | Time: {elapsed:.1f}s"
            )

    def update_preview(self):
        try:
            size = float(self.size_entry.get())
            files = int(self.file_count.get())
            unit = self.unit.get()

            total_bytes = int(size * (1024**2 if unit == "MB" else 1024**3))
            est = estimate(total_bytes, files)

            self.preview.configure(state="normal")
            self.preview.delete("0.0", "end")
            self.preview.insert(
                "end",
                f"📦 Files: {files}\n"
                f"📊 Avg: {est['avg'] / 1024 / 1024:.2f} MB\n"
                f"📉 Range: {est['min'] / 1024 / 1024:.2f} - {est['max'] / 1024 / 1024:.2f} MB\n"
                f"📁 Output: {self.output_path or 'Not selected'}\n",
            )
            self.preview.configure(state="disabled")

        except:
            pass
