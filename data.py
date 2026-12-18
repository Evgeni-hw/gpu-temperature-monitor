import pynvml

def get_gpu_temp():
    try:
        pynvml.nvmlInit()
        handle = pynvml.nvmlDeviceGetHandleByIndex(0)
        name = pynvml.nvmlDeviceGetName(handle)
        temperature = pynvml.nvmlDeviceGetTemperature(handle, 0)
        pynvml.nvmlShutdown()
        return name, temperature
    except Exception as e:
        print(f"[Ошибка] не удалось прочитать данные: {e}")
        return None

name, temp = get_gpu_temp()
print(f"Карта: {name}, Температура: {temp} °C")