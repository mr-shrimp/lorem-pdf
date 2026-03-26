import os
import uuid
import shutil
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

from core.pdf_builder import generate_pdf


def generate_pdfs(
    total_bytes, file_count, output_dir, overwrite, logger, progress, mode, stop_event
):
    total_bytes = int(total_bytes)
    file_count = int(file_count)

    if overwrite and os.path.exists(output_dir):
        shutil.rmtree(output_dir)

    os.makedirs(output_dir, exist_ok=True)

    size_per_file = int(total_bytes // file_count)

    total_generated = 0
    completed = 0

    start_time = time.time()

    def worker(i):
        if stop_event.is_set():
            return None

        file_name = f"{uuid.uuid4()}.pdf"
        path = os.path.join(output_dir, file_name)

        generate_pdf(path, size_per_file, mode)

        return os.path.getsize(path)

    with ThreadPoolExecutor(max_workers=os.cpu_count()) as executor:
        futures = [executor.submit(worker, i) for i in range(file_count)]

        for f in as_completed(futures):
            if stop_event.is_set():
                logger("🛑 Generation stopped")
                break

            result = f.result()
            if result is None:
                continue

            completed += 1
            total_generated += result

            elapsed = time.time() - start_time
            speed = (total_generated / (1024 * 1024)) / max(elapsed, 1)

            progress(completed / file_count)

            logger(
                f"📄 {completed}/{file_count} | "
                f"{result / (1024 * 1024):.2f} MB | "
                f"{speed:.2f} MB/s"
            )

    return total_generated
