import psutil
import time
import os
import keyboard
import socket

SERVER_HOST = socket.gethostname("localhost")
SERVER_PORT = 5000

print(socket.gethostbyname(socket.gethostname()))

def show_cpu():
    return f"CPU Usage: {psutil.cpu_percent(interval=None)}% | Per-core: {psutil.cpu_percent(interval=None, percpu=True)}"

def show_memory():
    mem = psutil.virtual_memory()
    return f"Memory: {mem.percent}% used ({mem.used/(1024**3):.2f} GB / {mem.total/(1024**3):.2f} GB)"

def show_disk():
    parts = psutil.disk_partitions()
    usage_info = []
    for part in parts:
        try:
            usage = psutil.disk_usage(part.mountpoint)
            usage_info.append(f"{part.device} {usage.percent}% used")
        except PermissionError:
            usage_info.append(f"{part.device} (no access)")
    return " | ".join(usage_info)

def show_processes():
    procs = sorted(psutil.process_iter(['pid','name','cpu_percent']), 
                   key=lambda p: p.info['cpu_percent'], reverse=True)[:5]
    return "Top Processes: " + ", ".join([f"{p.info['name']}({p.info['cpu_percent']}%)" for p in procs])

def show_sensors():
    try:
        battery = psutil.sensors_battery()
        if battery:
            return f"Battery: {battery.percent}% {'Charging' if battery.power_plugged else 'Discharging'}"
        return "Battery info not available"
    except Exception:
        return "Sensors not supported"

def send_key(e,conn):
        try:
            conn.sendall(e.name.encode())
        except Exception as ex:
            pass


def run_client(interval,selected,filepath):
    conn = None
    logfile = open(filepath, "w")

    while conn is None:
    
        try:
            temp_conn = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            temp_conn.connect((SERVER_HOST, SERVER_PORT))
            conn = temp_conn

        except ConnectionRefusedError:
            os.system("cls" if os.name == "nt" else "clear")
            print("---------- Live System Monitoring ----------")
            print()

            timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
            logfile.write(f"\n---------- {timestamp} ----------\n")

            for name, func in selected:
                info = func()
                print(f"{name}: {info}")
                print()
                logfile.write(f"{name}: {info}\n")

            logfile.flush()
            time.sleep(interval)

            if keyboard.is_pressed('esc'):
                print("\nESC pressed. Exiting monitoring...")
                print()
                break

    if(conn!=None):
        keyboard.on_press(lambda e: send_key(e, conn))

    try:
        while True:
            os.system("cls" if os.name == "nt" else "clear")
            print("---------- Live System Monitoring ----------")
            print()

            timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
            logfile.write(f"\n---------- {timestamp} ----------\n")

            for name, func in selected:
                info = func()
                print(f"{name}: {info}")
                print()
                logfile.write(f"{name}: {info}\n")

            logfile.flush()
            time.sleep(interval)

            if keyboard.is_pressed('esc'):
                print("\nESC pressed. Exiting monitoring...")
                print()
                break


    finally:
        logfile.close()
        print(f"Report saved to: {filepath}")


def menu():

    options = {
        "1": ("CPU", show_cpu),
        "2": ("Memory", show_memory),
        "3": ("Disk", show_disk),
        "4": ("Processes", show_processes),
        "5": ("Sensors", show_sensors)
    }

    print("---------- System Monitoring Menu ----------")
    for i,j in options.items():
        print(f"{i}. {j[0]}")
    print()

    choices = input("Choose options (comma separated, e.g. 1,2,4):")
    print()

    choices=choices.split(",")

    interval = float(input("Enter update interval (seconds): "))
    print()

    filepath = input("Enter full path and filename for report: ")
    print()

    selected = []
    for c in choices:
        key = c.strip()
        if key in options:
            selected.append(options[key])

    run_client(interval,selected,filepath)


if __name__ == "__main__":
    menu()