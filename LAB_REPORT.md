# LAB 5 Xây dựng quy trình Tự động

## Quy trình thực hiện

1. Tạo một kho mã nguồn mới trên GitHub
2. Cho AI hỗ trợ tạo ra file calculator.py và test_calculator.py
3. Lấy API của Gemini và lưu vào GitHub Secrects, tên là AI_API_KEY
4. Thêm tập tin Actions như trong hướng dẫn vào repo
5. Nhờ Gemini Pro 2.5 tạo ra phần code và phần test script (cung cấp toàn bộ phần yêu cầu lab 5)
6. Tiến hành tạo các push request để kiểm tra
7. Gặp lỗi và sửa lỗi
8. Hoàn chỉnh lab, hoàn chỉnh báo cáo

## Các prompt đã sử dụng

[Link tới đoạn hội thoại với Gemini](https://g.co/gemini/share/939e8693ba35)

### Claude Sonnet 4.0 (sau khi Gemini Pro hết lượt dùng)

<!--
###  ROLE
Bạn là một lập trình viên chính (Principal Engineer), chuyên về Python, Pytest, GitHub Actions, CI/CD

### INSTRUCTION
Sửa và hoàn thiện file #file:fix_code.py
### CONTEXT
Đã push #codebase  lên github, nhưng còn gặp lỗi ở bước 7 (của file #file:auto_fix.yml  và như hình ảnh đính kèm)
Thông báo lỗi ở bước 7 là "Run pytest
  pytest
  shell: /usr/bin/bash -e {0}
  env:
    pythonLocation: /opt/hostedtoolcache/Python/3.11.13/x64
    PKG_CONFIG_PATH: /opt/hostedtoolcache/Python/3.11.13/x64/lib/pkgconfig
    Python_ROOT_DIR: /opt/hostedtoolcache/Python/3.11.13/x64
    Python2_ROOT_DIR: /opt/hostedtoolcache/Python/3.11.13/x64
    Python3_ROOT_DIR: /opt/hostedtoolcache/Python/3.11.13/x64
    LD_LIBRARY_PATH: /opt/hostedtoolcache/Python/3.11.13/x64/lib
============================= test session starts ==============================
platform linux -- Python 3.11.13, pytest-8.4.2, pluggy-1.6.0
rootdir: /home/runner/work/auto_patch/auto_patch
collected 0 items / 1 error

==================================== ERRORS ====================================
_____________________ ERROR collecting test_calculator.py ______________________
/opt/hostedtoolcache/Python/3.11.13/x64/lib/python3.11/site-packages/_pytest/python.py:498: in importtestmodule
    mod = import_path(
/opt/hostedtoolcache/Python/3.11.13/x64/lib/python3.11/site-packages/_pytest/pathlib.py:587: in import_path
    importlib.import_module(module_name)
/opt/hostedtoolcache/Python/3.11.13/x64/lib/python3.11/importlib/__init__.py:126: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
<frozen importlib._bootstrap>:1204: in _gcd_import
    ???
<frozen importlib._bootstrap>:1176: in _find_and_load
    ???
<frozen importlib._bootstrap>:1147: in _find_and_load_unlocked
    ???
<frozen importlib._bootstrap>:690: in _load_unlocked
    ???
/opt/hostedtoolcache/Python/3.11.13/x64/lib/python3.11/site-packages/_pytest/assertion/rewrite.py:186: in exec_module
    exec(co, module.__dict__)
test_calculator.py:3: in <module>
    from calculator import add, subtract
E     File "/home/runner/work/auto_patch/auto_patch/calculator.py", line 1
E       ```python
E       ^
E   SyntaxError: invalid syntax
=========================== short test summary info ============================
ERROR test_calculator.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
=============================== 1 error in 0.13s ===============================
Error: Process completed with exit code 2."

### OUTPUT
fix_code.py đã được cập nhật

Ngoài ra còn có đính kèm bức ảnh hiện trạng chạy actions trên github
 -->

## Các khó khăn và hướng giải quyết

- Định dạng file auto_fix.yml trong tài liệu khi copy trực tiếp vào GitHub tập tin `.yml` bị lỗi thụt dòng -> Cho ChatGPT định dạng lại toàn bộ tập tin
- File auto_fix.yml không có write permission -> kết hợp với Copilot của GitHub, phân tích lỗi log Actions và đưa ra giải pháp
