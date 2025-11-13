import os
import requests
from tkinter import *
from tkinter import messagebox
from tkinter.ttk import Progressbar
from unidecode import unidecode

# =========================
# Cấu hình
# =========================
PEXELS_API_KEY = "YOUR_API_KEY"  # Thay bằng API Key Pexels của bạn
OUTPUT_ROOT = "Bot_Tai_Anh"      # Thư mục gốc chứa các folder món ăn
NUM_IMAGES = 10                  # Số ảnh muốn tải cho mỗi món

os.makedirs(OUTPUT_ROOT, exist_ok=True)

# =========================
# Mapping tên món ăn Việt -> tiếng Anh
# =========================
FOOD_MAPPING = {
    "Phở": "Pho",
    "Bún bò": "Bun bo",
    "Mì Quảng": "Mi Quang",
    "Bánh mì": "Banh mi",
    "Gỏi cuốn": "Spring roll"
    # Thêm các món khác nếu cần
}

# =========================
# Hàm tải ảnh từ Pexels
# =========================
def download_images(food_name, progress_var):
    folder_path = os.path.join(OUTPUT_ROOT, food_name)
    os.makedirs(folder_path, exist_ok=True)

    query = FOOD_MAPPING.get(food_name, unidecode(food_name))
    headers = {"Authorization": PEXELS_API_KEY}
    url = f"https://api.pexels.com/v1/search?query={query}&per_page={NUM_IMAGES}"

    try:
        response = requests.get(url, headers=headers)
        data = response.json()
        photos = data.get('photos', [])

        if not photos:
            messagebox.showinfo("Thông báo", f"Không tìm thấy ảnh cho '{food_name}' ({query})")
            return

        progress_var.set(0)
        progress_step = 100 / len(photos)

        for i, photo in enumerate(photos):
            img_url = photo['src']['large']
            img_data = requests.get(img_url).content
            with open(f"{folder_path}/{food_name}_{i+1}.jpg", "wb") as f:
                f.write(img_data)
            progress_var.set((i+1)*progress_step)
            root.update_idletasks()

        messagebox.showinfo("Hoàn thành", f"Đã tải xong {len(photos)} ảnh cho '{food_name}'")

    except Exception as e:
        messagebox.showerror("Lỗi", f"Đã xảy ra lỗi: {e}")

# =========================
# Giao diện Tkinter
# =========================
def start_download():
    food_input = entry.get().strip()
    if not food_input:
        messagebox.showwarning("Cảnh báo", "Vui lòng nhập tên món ăn!")
        return

    food_list = [f.strip() for f in food_input.split(",") if f.strip()]
    for food in food_list:
        download_images(food, progress_var)

root = Tk()
root.title("Bot Tải Ảnh Món Ăn")
root.geometry("500x250")

Label(root, text="Nhập tên món ăn (ví dụ: Phở, Bún bò, Mì Quảng):").pack(pady=10)
entry = Entry(root, width=50)
entry.pack(pady=5)

progress_var = DoubleVar()
progress = Progressbar(root, variable=progress_var, maximum=100, length=400)
progress.pack(pady=20)

Button(root, text="Tải ảnh", command=start_download, bg="#4CAF50", fg="white", padx=20, pady=5).pack(pady=10)

root.mainloop()
