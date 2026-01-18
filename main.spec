# -*- mode: python ; coding: utf-8 -*-
import os
import site
import py_mini_racer
from PyInstaller.utils.hooks import collect_data_files, collect_dynamic_libs

# 获取 py_mini_racer 路径
py_mini_racer_path = os.path.dirname(py_mini_racer.__file__)

# 收集所有 .py 文件
py_files = [f for f in os.listdir(py_mini_racer_path) if f.endswith('.py')]

# 收集 py_mini_racer 的所有数据文件
mini_racer_datas = [
    (os.path.join(py_mini_racer_path, 'icudtl.dat'), '.'),
    (os.path.join(py_mini_racer_path, 'snapshot_blob.bin'), '.'),
] + [(os.path.join(py_mini_racer_path, f), '.') for f in py_files]

# 添加 DLL 文件
mini_racer_binaries = [
    (os.path.join(py_mini_racer_path, 'mini_racer.dll'), '.'),
]

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=mini_racer_binaries,
    datas=[
        ('sign.js', '.'),
        ('sign_v0.js', '.'),
        ('protobuf', 'protobuf'),
    ] + mini_racer_datas,
    hiddenimports=[
        'requests',
        'betterproto',
        'websocket',
        'execjs',
        'protobuf',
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
    ],
    hookspath=['.'],
    hooksconfig={},
    runtime_hooks=['runtime-hook.py'],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='main',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
