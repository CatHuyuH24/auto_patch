# .github/scripts/fix_code.py

import os
import google.generativeai as genai
import sys
import re # Thư viện regular expression để xử lý chuỗi

# --- Cấu hình ---
SOURCE_FILE = 'calculator.py'
LOG_FILE = 'test_results.log'
MODEL_NAME = 'gemini-1.5-flash'

# --- Lấy API Key từ GitHub Secrets ---
api_key = os.environ.get("AI_API_KEY")
if not api_key:
    print("Lỗi: Biến môi trường AI_API_KEY chưa được thiết lập.")
    sys.exit(1)

genai.configure(api_key=api_key)

# --- Đọc mã nguồn và log lỗi từ các file ---
try:
    with open(SOURCE_FILE, 'r', encoding='utf-8') as f:
        source_code = f.read()
    with open(LOG_FILE, 'r', encoding='utf-8') as f:
        error_log = f.read()
except FileNotFoundError as e:
    print(f"Lỗi: không tìm thấy file {e.filename}.")
    sys.exit(1)

# --- Xây dựng Prompt chi tiết cho AI ---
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

**Pytest Error Log:**
```
{error_log}
```

### HALLMARKS
- Your response must be ONLY the raw Python code.
- Do not include explanations, apologies, introductions, or any text outside of the Python code block.
- Do not use Markdown formatting like ```python ... ``` in your response.
- The code you provide will be written directly to a file and executed, so it must be perfect.
"""

# --- Gửi yêu cầu đến AI và xử lý phản hồi ---
print("Đang gửi yêu cầu đến AI...")
try:
    model = genai.GenerativeModel(MODEL_NAME)
    response = model.generate_content(prompt)
    
    # --- Xử lý và làm sạch output từ AI một cách mạnh mẽ ---
    raw_response = response.text.strip()
    
    # Sử dụng regular expression để trích xuất code từ trong khối Markdown
    # Mẫu này tìm kiếm khối code bắt đầu bằng ```python hoặc ``` và kết thúc bằng ```
    code_match = re.search(r'```(?:python)?\s*\n(.*?)\n```', raw_response, re.DOTALL)
    
    if code_match:
        # Nếu tìm thấy khối code trong markdown, trích xuất nội dung
        fixed_code = code_match.group(1).strip()
        print("✅ Đã trích xuất code từ khối Markdown")
    else:
        # Nếu không có khối markdown, sử dụng toàn bộ response
        fixed_code = raw_response.strip()
        print("✅ Sử dụng toàn bộ response làm code")
    
    # Kiểm tra xem code có hợp lệ không
    if not fixed_code or fixed_code.startswith('```') or fixed_code.endswith('```'):
        print("❌ Code không hợp lệ hoặc vẫn chứa markdown formatting")
        print(f"Raw response: {raw_response[:200]}...")
        sys.exit(1)
    
except Exception as e:
    print(f"❌ Lỗi khi gửi yêu cầu đến AI: {e}")
    sys.exit(1)

# --- Ghi code đã sửa vào file ---
try:
    with open(SOURCE_FILE, 'w', encoding='utf-8') as f:
        f.write(fixed_code)
    print(f"✅ Đã ghi code đã sửa vào file {SOURCE_FILE}")
    
    # In một phần của code để kiểm tra
    print(f"📝 Nội dung đã ghi (50 ký tự đầu): {fixed_code[:50]}...")
    
except Exception as e:
    print(f"❌ Lỗi khi ghi file: {e}")
    sys.exit(1)

print("🎉 Hoàn tất quá trình sửa code!")