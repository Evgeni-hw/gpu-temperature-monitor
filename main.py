from data import get_gpu_temp
import time

while True:
    result = get_gpu_temp()
    if result is not None:
        name, temp = result
        print(f"видеокарта: {name} - текущая температура: {temp}")
    else:
        print("Ошибка чтения")
    time.sleep(1)
