# python-basic

> **Language:** English | [Bahasa Indonesia](#bahasa-indonesia)

A collection of my Python learning notes and practice scripts, covering the fundamentals from variables and loops all the way to OOP, file handling, and basic GUI.

I put this repo together as a personal reference and part of my portfolio—mostly small, focused scripts written while practicing each concept step by step.

## What's Inside

The folders are numbered in the order I learned them:

**Basics & Data Types**
- [01.variables](./01.variables) — Variables and basic output
- [02.int_and_float](./02.int_and_float) — Numbers (`int` and `float`)
- [03.string](./03.string) — Strings and string manipulation
- [04.list_aka_array](./04.list_aka_array) — Lists

**Control Flow & Loops**
- [05.if_elif_else](./05.if_elif_else) — Conditional statements
- [06.for_loops](./06.for_loops) — Basic `for` loops
- [07.for_loops_range_break](./07.for_loops_range_break) — `range()` and `break`
- [08.for_loops_continue_pass](./08.for_loops_continue_pass) — `continue` and `pass`
- [09.while_loops](./09.while_loops) — `while` loops

**Functions & Scope**
- [10.function](./10.function) — Defining and calling functions
- [11.function_and_args](./11.function_and_args) — Function arguments
- [12.function_return_value](./12.function_return_value) — Return values
- [13.lambda_function](./13.lambda_function) — Lambda expressions
- [14.global_scope](./14.global_scope) — Variable scope (`global` vs local)

**Data Structures & Iteration**
- [15.list_advanced](./15.list_advanced) — More list operations
- [16.stacks_and_queues](./16.stacks_and_queues) — Stack and queue behavior with lists
- [17.tuple](./17.tuple) — Tuples
- [18.set_data_type](./18.set_data_type) — Sets
- [19.dictionary](./19.dictionary) — Dictionaries
- [20.looping_technique](./20.looping_technique) — Useful looping patterns (`enumerate`, `zip`, etc.)

**Modules & Packages**
- [21.modules](./21.modules) — Creating and using modules
- [22.modules_import](./22.modules_import) — Different ways to `import`
- [23.packages](./23.packages) — Structuring packages (`__init__.py`)
- [24.__main__](./24.__main__) — Using `if __name__ == "__main__":`

**Object-Oriented Programming (OOP)**
- [25.class](./25.class) — Classes and objects
- [27.class_with___init__](./27.class_with___init__) — Constructors with `__init__`
- [28.private_attribute](./28.private_attribute) — Private attributes and encapsulation
- [29.class_variable](./29.class_variable) — Class variables vs instance variables
- [30.basic_inheritance](./30.basic_inheritance) — Inheritance basics

**Files, GUI, Packages & Error Handling**
- [31.input_output_file](./31.input_output_file) — Reading and writing `.txt` files
- [32.tkinter_gui_intro](./32.tkinter_gui_intro) — Simple GUI intro using `tkinter`
- [33.external_package](./33.external_package) — Trying out external packages (`numpy` and `Pillow`)
- [34.virtual_env](./34.virtual_env) — Notes on virtual environments
- [35.try_and_exception](./35.try_and_exception) — Handling errors with `try` / `except`

## Running the Scripts

Most scripts only use Python's standard library, so you can run them directly with Python 3:

```bash
python3 01.variables/helloworld.py
```

A couple of folders need extra setup if you want to run them:
- **`33.external_package`**: uses `numpy` and `Pillow` (`pip install numpy pillow`), and expects to be run from inside that folder so it can find `Tawheed.jpg`.
- **`32.tkinter_gui_intro`**: requires `tkinter` (usually included with Python, though some Linux distros package it separately).

---

## Bahasa Indonesia

> [Back to English](#python-basic)

Repo ini berisi catatan dan latihan Python dasar yang saya tulis waktu belajar dari nol—mulai dari variabel, perulangan, fungsi, struktur data, OOP, sampai baca/tulis file dan error handling.

Selain buat arsip pribadi kalau sewaktu-waktu butuh ngecek sintaks dasar, repo ini juga saya rapikan sebagai bagian dari portfolio belajar saya.

### Isi Repo

Folder-foldernya diurutkan sesuai alur belajar:

**Dasar & Tipe Data**
- [01.variables](./01.variables) — Variabel dan output dasar
- [02.int_and_float](./02.int_and_float) — Tipe data angka (`int` dan `float`)
- [03.string](./03.string) — String dan manipulasi teks
- [04.list_aka_array](./04.list_aka_array) — List

**Percabangan & Perulangan**
- [05.if_elif_else](./05.if_elif_else) — Kondisi `if`, `elif`, `else`
- [06.for_loops](./06.for_loops) — Perulangan `for` dasar
- [07.for_loops_range_break](./07.for_loops_range_break) — Penggunaan `range()` dan `break`
- [08.for_loops_continue_pass](./08.for_loops_continue_pass) — Penggunaan `continue` dan `pass`
- [09.while_loops](./09.while_loops) — Perulangan `while`

**Fungsi & Scope**
- [10.function](./10.function) — Cara membuat dan memanggil fungsi
- [11.function_and_args](./11.function_and_args) — Argumen pada fungsi
- [12.function_return_value](./12.function_return_value) — Return value
- [13.lambda_function](./13.lambda_function) — Lambda function
- [14.global_scope](./14.global_scope) — Scope variabel (`global` vs lokal)

**Struktur Data & Teknik Looping**
- [15.list_advanced](./15.list_advanced) — Operasi list lanjutan
- [16.stacks_and_queues](./16.stacks_and_queues) — Konsep stack dan queue dengan list
- [17.tuple](./17.tuple) — Tuple
- [18.set_data_type](./18.set_data_type) — Set
- [19.dictionary](./19.dictionary) — Dictionary
- [20.looping_technique](./20.looping_technique) — Teknik looping (`enumerate`, `zip`, dll.)

**Module & Package**
- [21.modules](./21.modules) — Membuat dan memakai module
- [22.modules_import](./22.modules_import) — Variasi cara `import`
- [23.packages](./23.packages) — Membuat package dengan `__init__.py`
- [24.__main__](./24.__main__) — Penggunaan `if __name__ == "__main__":`

**Object-Oriented Programming (OOP)**
- [25.class](./25.class) — Class dan object
- [27.class_with___init__](./27.class_with___init__) — Constructor dengan `__init__`
- [28.private_attribute](./28.private_attribute) — Private attribute & enkapsulasi dasar
- [29.class_variable](./29.class_variable) — Class variable vs instance variable
- [30.basic_inheritance](./30.basic_inheritance) — Dasar inheritance (pewarisan)

**File, GUI, Package Eksternal & Error Handling**
- [31.input_output_file](./31.input_output_file) — Baca dan tulis file `.txt`
- [32.tkinter_gui_intro](./32.tkinter_gui_intro) — Pengenalan GUI sederhana pakai `tkinter`
- [33.external_package](./33.external_package) — Nyobain package eksternal (`numpy` dan `Pillow`)
- [34.virtual_env](./34.virtual_env) — Catatan singkat soal virtual environment
- [35.try_and_exception](./35.try_and_exception) — Menangani error dengan `try` / `except`

### Cara Menjalankan

Hampir semua script di sini cuma pakai library bawaan Python, jadi bisa langsung dijalankan pakai Python 3:

```bash
python3 01.variables/helloworld.py
```

Ada dua folder yang butuh catatan tambahan:
- **`33.external_package`**: pakai `numpy` dan `Pillow` (`pip install numpy pillow`), dan sebaiknya dijalankan dari dalam foldernya langsung supaya file `Tawheed.jpg` terbaca.
- **`32.tkinter_gui_intro`**: butuh `tkinter` (biasanya sudah ada di instalasi Python bawaan, kecuali di beberapa distro Linux).
