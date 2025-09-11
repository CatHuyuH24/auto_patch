# .github/scripts/fix_code.py

import os
import google.generativeai as genai
import sys

# --- Cấu hình ---
SOURCE_FILE = 'calculator.py'
LOG_FILE = 'test_results.log'
MODEL_NAME = 'gemini-1.5-flash' # Hoặc 'gemini-pro'

# --- Lấy API Key ---
api_key = os.environ.get("AI_API_KEY")
if not api_key:
    print("Lỗi: Biến môi trường AI_API_KEY chưa được thiết lập.")
    sys.exit(1)

genai.configure(api_key=api_key)

# --- Đọc mã nguồn và log lỗi ---
try:
    with open(SOURCE_FILE, 'r', encoding='utf-8') as f:
        source_code = f.read()
    with open(LOG_FILE, 'r', encoding='utf-8') as f:
        error_log = f.read()
except FileNotFoundError as e:
    print(f"Lỗi: không tìm thấy file {e.filename}.")
    sys.exit(1)

# --- Xây dựng Prompt ---
# Prompt này được thiết kế cẩn thận để AI chỉ trả về code
prompt = f"""
### ROLE
You are a world-class Python programmer and an expert debugger acting as an automated CI/CD tool.

### INSTRUCTION
Analyze the provided Python source code and the corresponding pytest error log. Your task is to find the bug and fix it.
You MUST provide ONLY the complete, corrected, and runnable Python code for the file `{SOURCE_FILE}`.

### CONTEXT
**Source Code (`{SOURCE_FILE}`):**
```python
{source_code}
```
### Pytest Error Log:
```python
{error_log}
```
### HALLMARKS
- Your response must be ONLY the raw Python code.
- Do not include explanations, apologies, introductions, or any text outside of the Python code block.
- Do not use Markdown formatting like python ...  in your response.
- The code you provide will be written directly to a file and executed, so it must be perfect.
"""

# --- Gọi API ---
print("Đang gửi yêu cầu đến AI...")
try:
    model = genai.GenerativeModel(MODEL_NAME)
    response = model.generate_content(prompt)
    # --- Xử lý và làm sạch output từ AI ---
    fixed_code = response.text.strip()

    # Kiểm tra cơ bản xem AI có trả về code hợp lệ không
    if "def " not in fixed_code or "return " not in fixed_code:
        print("Lỗi: AI không trả về một đoạn code Python hợp lệ.")
        print("--- AI Response ---")
        print(fixed_code)
        print("-------------------")
        sys.exit(1)

    # --- Áp dụng bản vá ---
    print("AI đã đề xuất bản vá. Đang ghi đè file...")
    with open(SOURCE_FILE, 'w', encoding='utf-8') as f:
        f.write(fixed_code)

    print(f"File `{SOURCE_FILE}` đã được cập nhật thành công.")
    print("--- Code mới ---")
    print(fixed_code)
    print("----------------")
except Exception as e:
    print(f"Đã xảy ra lỗi khi gọi AI API: {e}")
    sys.exit(1)