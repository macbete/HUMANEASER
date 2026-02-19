"""
Fichier de configuration HumanEaser v1.1 - Correctif py2app 2026
"""
from setuptools import setup
import os

APP = ['humanize_app.py']
DATA_FILES = []
if os.path.exists('humaneaser.icns'):
    DATA_FILES.append(('', ['humaneaser.icns']))

OPTIONS = {
    'argv_emulation': False, # Souvent préférable à False pour éviter les conflits de path
    'iconfile': 'humaneaser.icns',
    'packages': ['pedalboard', 'ttkthemes', 'numpy', 'soundfile'],
    'includes': ['pedalboard.plugins'], # Crucial pour charger les VST internes de Spotify
    'plist': {
        'CFBundleName': "HumanEaser",
        'CFBundleDisplayName': "HumanEaser",
        'CFBundleIdentifier': "com.humaneaser.app",
        'CFBundleVersion': "1.1.0",
        'CFBundleShortVersionString': "1.1.0",
    },
}

setup(
    app=APP,
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
)