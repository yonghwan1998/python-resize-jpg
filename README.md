# JPG Resizer (Windows Executable)

이 프로젝트는 **Windows 실행 파일(.exe)** 형태로 동작하는 이미지 리사이저입니다.  
실행 파일과 **같은 폴더에 있는 모든 JPG/JPEG 이미지의 해상도를 낮춘 뒤**,  
지정된 폴더(`output_low`)에 결과 이미지를 저장합니다.

---

## 📌 주요 기능

- JPG / JPEG 파일 자동 탐색
- 해상도 비율 기반 축소 (기본 50%)
- JPEG 품질 조절 (기본 60)
- 결과 파일 자동 폴더 분리
- 처리 결과 로그 생성
- Windows 실행 파일(.exe) 단일 파일 배포

---

## 📁 폴더 구조 예시

```
images/
 ├─ photo1.jpg
 ├─ photo2.jpg
 ├─ photo3.jpeg
 ├─ jpg_resizer.exe
 └─ output_low/
     ├─ photo1_low.jpg
     ├─ photo2_low.jpg
     ├─ photo3_low.jpg
     └─ _resize_log.txt
```

---

# 👤 사용자 매뉴얼 (User Manual)

## 1️⃣ 사용 방법

1. `jpg_resizer.exe` 파일을 **JPG 이미지들이 들어 있는 폴더**에 복사합니다.
2. 실행 파일을 **더블 클릭**합니다.
3. 처리 완료 메시지가 표시됩니다.
4. 같은 폴더에 `output_low` 폴더가 생성되고,  
   해상도가 낮아진 이미지들이 저장됩니다.

---

## 2️⃣ 결과 파일 설명

| 파일 | 설명 |
|----|----|
| `*_low.jpg` | 해상도 축소된 결과 이미지 |
| `_resize_log.txt` | 처리 성공/실패 로그 |

---

## 3️⃣ 주의사항

- 원본 이미지는 **절대 수정되지 않습니다**
- PNG, WebP 등은 처리되지 않습니다
- 실행 파일과 다른 폴더의 이미지는 처리되지 않습니다

---

# 🧑‍💻 개발자 매뉴얼 (Developer Manual)

## 1️⃣ 개발 환경

- Python 3.10 이상
- Windows 10/11
- 사용 라이브러리
  - Pillow
  - PyInstaller

---

## 2️⃣ 라이브러리 설치

```bash
pip install pillow pyinstaller
```

---

## 3️⃣ 주요 설정 값

```python
OUTPUT_DIR_NAME = "output_low"
SCALE = 0.5
JPEG_QUALITY = 60
SKIP_ALREADY_OUTPUT = True
```

| 옵션 | 설명 |
|----|----|
| SCALE | 해상도 축소 비율 |
| JPEG_QUALITY | JPEG 압축 품질 |
| OUTPUT_DIR_NAME | 결과 폴더 이름 |

---

## 4️⃣ exe 빌드 방법

```bash
pyinstaller --onefile --noconsole --name jpg_resizer bulk_resize_jpg.py
```

### 생성 파일
```
dist/jpg_resizer.exe
```

---

## 5️⃣ 동작 원리 요약

1. 실행 파일 위치 기준 디렉토리 탐색
2. `.jpg`, `.jpeg` 필터링
3. 해상도 축소 (LANCZOS)
4. JPEG 재압축 저장
5. 로그 기록 및 완료 알림 표시

---

## 📄 라이선스

본 프로젝트는 개인 및 상업적 용도로 자유롭게 사용 가능합니다.
