import os, subprocess, sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
py = sys.executable.replace("pythonw.exe", "python.exe")
subprocess.check_call([py, "-m", "pip", "install", "pyinstaller"])
subprocess.check_call([py, "-m", "PyInstaller", "--onefile", "--windowed",
                       "--name", "SPD_Editor", "spd_editor.pyw"])
print("완료: dist 폴더의 SPD_Editor.exe")
