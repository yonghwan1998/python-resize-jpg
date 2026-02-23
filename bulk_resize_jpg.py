import os
import sys
from PIL import Image

# =========================
# 설정값 (원하는 대로 바꿔도 됨)
# =========================
OUTPUT_DIR_NAME = "output_low"   # 결과 저장 폴더 (exe와 같은 경로에 생성)
SCALE = 0.5                      # 해상도 축소 비율 (0.5 = 가로/세로 50%)
JPEG_QUALITY = 60                # 1~95 (낮을수록 화질/용량 감소)
SKIP_ALREADY_OUTPUT = True       # output 폴더 안 파일은 스킵
# =========================


def get_base_dir() -> str:
    """
    - exe로 패키징된 경우: exe가 있는 폴더
    - py로 실행하는 경우: 스크립트가 있는 폴더
    """
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))


def is_jpg(filename: str) -> bool:
    lower = filename.lower()
    return lower.endswith(".jpg") or lower.endswith(".jpeg")


def safe_open_image(path: str) -> Image.Image | None:
    try:
        img = Image.open(path)
        img.load()
        return img
    except Exception:
        return None


def resize_and_save(img: Image.Image, out_path: str):
    # 모드 보정 (특히 PNG/CMYK/팔레트 등 대비)
    if img.mode not in ("RGB", "L"):
        img = img.convert("RGB")

    w, h = img.size
    new_w = max(1, int(w * SCALE))
    new_h = max(1, int(h * SCALE))

    # 해상도 축소
    img = img.resize((new_w, new_h), Image.LANCZOS)

    # 저장
    img.save(out_path, format="JPEG", quality=JPEG_QUALITY, optimize=True)


def main():
    base_dir = get_base_dir()
    out_dir = os.path.join(base_dir, OUTPUT_DIR_NAME)
    os.makedirs(out_dir, exist_ok=True)

    log_path = os.path.join(out_dir, "_resize_log.txt")
    processed = 0
    skipped = 0
    failed = 0

    with open(log_path, "w", encoding="utf-8") as log:
        log.write(f"[BASE] {base_dir}\n")
        log.write(f"[OUT ] {out_dir}\n")
        log.write(f"[SCALE] {SCALE}, [QUALITY] {JPEG_QUALITY}\n\n")

        for name in os.listdir(base_dir):
            in_path = os.path.join(base_dir, name)

            # 파일만 처리
            if not os.path.isfile(in_path):
                continue

            # jpg/jpeg만
            if not is_jpg(name):
                continue

            # output 폴더 내부 파일 스킵 (혹시 같은 폴더에 있을 경우 대비)
            if SKIP_ALREADY_OUTPUT and os.path.commonpath([in_path, out_dir]) == out_dir:
                skipped += 1
                continue

            # 같은 이름으로 output에 저장
            out_path = os.path.join(out_dir, os.path.splitext(name)[0] + "_low.jpg")

            img = safe_open_image(in_path)
            if img is None:
                failed += 1
                log.write(f"[FAIL] open: {name}\n")
                continue

            try:
                resize_and_save(img, out_path)
                processed += 1
                log.write(f"[OK  ] {name} -> {os.path.basename(out_path)}\n")
            except Exception as e:
                failed += 1
                log.write(f"[FAIL] save: {name} ({e})\n")

    # 콘솔 없이 exe 실행 시 확인용 (윈도우 메시지 박스)
    try:
        import tkinter as tk
        from tkinter import messagebox

        root = tk.Tk()
        root.withdraw()
        messagebox.showinfo(
            "완료",
            f"처리 완료!\n\n성공: {processed}\n스킵: {skipped}\n실패: {failed}\n\n결과 폴더: {out_dir}"
        )
    except Exception:
        # tkinter가 막혔거나 환경 이슈면 조용히 종료
        pass


if __name__ == "__main__":
    main()