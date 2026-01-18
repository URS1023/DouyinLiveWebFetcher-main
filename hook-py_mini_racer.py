from PyInstaller.utils.hooks import collect_data_files, collect_dynamic_libs

datas = collect_data_files('py_mini_racer')
binaries = collect_dynamic_libs('py_mini_racer')

hiddenimports = [
    'py_mini_racer',
    'py_mini_racer.py_mini_racer',
    'py_mini_racer._mini_racer',
    'py_mini_racer._context',
    'py_mini_racer._dll',
    'py_mini_racer._abstract_context',
    'py_mini_racer._numeric',
    'py_mini_racer._objects',
    'py_mini_racer._sync_future',
    'py_mini_racer._types',
    'py_mini_racer._value_handle',
    'py_mini_racer.__about__',
]
