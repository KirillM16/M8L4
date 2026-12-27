import time
import psutil

GIB = 1024 ** 3


def uptime_report() -> str:
    seconds = int(time.time() - psutil.boot_time())
    days, rem = divmod(seconds, 86400)
    hours, rem = divmod(rem, 3600)
    minutes = rem // 60
    return f"Время работы системы: {days} д {hours} ч {minutes} мин"


def cpu_report() -> str:
    return "\n".join([
        f"Количество логических процессоров: {psutil.cpu_count(logical=True)}",
        f"Количество физических процессоров: {psutil.cpu_count(logical=False)}",
        f"Загрузка процессора: {psutil.cpu_percent(interval=1)}%",
    ])


def ram_report() -> str:
    memory = psutil.virtual_memory()
    return "\n".join([
        f"Всего ОЗУ: {round(memory.total / GIB, 2)} ГиБ",
        f"Использовано ОЗУ: {round(memory.used / GIB, 2)} ГиБ",
        f"Доступно ОЗУ: {round(memory.available / GIB, 2)} ГиБ",
        f"Занято ОЗУ: {memory.percent}% или "
        f"{round((memory.total - memory.available) / GIB, 2)} ГиБ",
    ])