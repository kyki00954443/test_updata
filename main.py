import requests
import importlib.util
import sys

def load_module_from_url(url, module_name):
    response = requests.get(url)
    if response.status_code != 200:
        return None

    # Зберігаємо код у тимчасовий файл
    with open(f"{module_name}.py", "w", encoding="utf-8") as f:
        f.write(response.text)

    # Завантажуємо модуль динамічно
    spec = importlib.util.spec_from_file_location(module_name, f"{module_name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    sys.modules[module_name] = module
    return module

# Приклад використання:
url = "https://raw.githubusercontent.com/<твій_нік>/banal_module/main/hello_module.py"
module = load_module_from_url(url, "hello_module")
print(module.greet("Kyki"))  # "Привіт, Kyki! Це банальний модуль."
