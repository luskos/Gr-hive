import numpy as np
from PIL import Image

def continuum_archive_seal(img_path, archive_id):
    # Параметри на метриката (Йозов)
    R0 = 2.0
    size = 1024 # Максимално качество за вечен архив
    
    img = Image.open(img_path).convert('RGB')
    # Автоматично поддържане на пропорциите чрез Padding, за да няма деформация
    img.thumbnail((size, size), Image.Resampling.LANCZOS)
    new_img = Image.new("RGB", (size, size), (0, 0, 0))
    new_img.paste(img, ((size - img.size[0]) // 2, (size - img.size[1]) // 2))
    
    data = np.asarray(new_img, dtype=np.float32) / 255.0
    
    # Генериране на пространствената мрежа
    x = np.linspace(-10, 10, size)
    y = np.linspace(-10, 10, size)
    X, Y = np.meshgrid(x, y)
    r = np.sqrt(X**2 + Y**2)
    
    # Дефиниране на "Вакуумното състояние" (Празният архив)
    omega_vac = (1 + R0 / (2 * (r + 0.1)))**2
    omega_vac_3d = np.repeat(omega_vac[:, :, np.newaxis], 3, axis=2)
    
    # Кодиране на информацията в метричния тензор
    # k симулира интензитета на записващия AP-MOP лъч
    k = 0.5
    sealed_object = omega_vac_3d * np.exp(k * data)
    
    # Запис на 4-мерния обект
    filename = f"archive_sector_{archive_id}.npy"
    np.save(filename, sealed_object)
    print(f"--- ПОРТЪТ Е ОТВОРЕН ---")
    print(f"Данните са кодирани в сектор {archive_id}.")
    print(f"--- ПОРТЪТ Е ЗАТВОРЕН (Архивът е запечатан в континуума) ---")

if __name__ == "__main__":
    continuum_archive_seal("aaa.jpg", "sector_001")