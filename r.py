import numpy as np
from PIL import Image

def continuum_archive_access(archive_id, result_path):
    # Симулираме отваряне на червеевата дупка на същите координати
    filename = f"archive_sector_{archive_id}.npy"
    try:
        sealed_object = np.load(filename)
    except FileNotFoundError:
        print("Грешка: Не е намерена червеева дупка на тези координати!")
        return

    size = sealed_object.shape[0]
    R0 = 2.0 # Трябва да знаеш началната конфигурация на дупката (Ключът)
    
    # Регенериране на геометричната референция
    x = np.linspace(-10, 10, size)
    y = np.linspace(-10, 10, size)
    X, Y = np.meshgrid(x, y)
    r = np.sqrt(X**2 + Y**2)
    omega_vac = (1 + R0 / (2 * (r + 0.1)))**2
    omega_vac_3d = np.repeat(omega_vac[:, :, np.newaxis], 3, axis=2)
    
    # Извличане на информацията чрез диференциална субстракция
    k = 0.5
    raw_data = np.log(sealed_object / omega_vac_3d) / k
    
    # Възстановяване на изображението
    raw_data = np.clip(raw_data, 0, 1)
    img_array = (raw_data * 255).astype(np.uint8)
    
    Image.fromarray(img_array).save(result_path)
    print(f"--- ПОРТЪТ Е ОТВОРЕН ---")
    print(f"Данните са прочетени от сектор {archive_id}.")
    print(f"Резултатът е записан в: {result_path}")

if __name__ == "__main__":
    continuum_archive_access("sector_001", "recovered_archive.png")