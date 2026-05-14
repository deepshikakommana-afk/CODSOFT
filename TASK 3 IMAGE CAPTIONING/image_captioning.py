import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
from transformers import BlipProcessor, BlipForConditionalGeneration
import torch

# =========================
# LOAD AI MODEL
# =========================

processor = BlipProcessor.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

model = BlipForConditionalGeneration.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

# =========================
# MAIN WINDOW
# =========================

window = tk.Tk()
window.title("AI Image Captioning")
window.geometry("900x700")
window.configure(bg="#1e1e1e")

# =========================
# TITLE
# =========================

title = tk.Label(
    window,
    text="AI Image Captioning System",
    font=("Arial", 24, "bold"),
    bg="#1e1e1e",
    fg="white"
)

title.pack(pady=20)

# =========================
# IMAGE LABEL
# =========================

image_label = tk.Label(window, bg="#1e1e1e")
image_label.pack(pady=20)

# =========================
# CAPTION LABEL
# =========================

caption_label = tk.Label(
    window,
    text="Caption will appear here",
    font=("Arial", 16),
    wraplength=700,
    bg="#1e1e1e",
    fg="#00ffcc"
)

caption_label.pack(pady=20)

# =========================
# GENERATE CAPTION
# =========================

def generate_caption(image_path):

    image = Image.open(image_path).convert("RGB")

    inputs = processor(images=image, return_tensors="pt")

    output = model.generate(**inputs)

    caption = processor.decode(output[0], skip_special_tokens=True)

    return caption

# =========================
# UPLOAD IMAGE
# =========================

def upload_image():

    file_path = filedialog.askopenfilename(
        filetypes=[
            ("Image Files", "*.jpg *.jpeg *.png")
        ]
    )

    if file_path:

        # Display image
        image = Image.open(file_path)

        image = image.resize((400, 400))

        photo = ImageTk.PhotoImage(image)

        image_label.config(image=photo)

        image_label.image = photo

        # Generate caption
        caption = generate_caption(file_path)

        caption_label.config(
            text=f"Generated Caption:\n{caption}"
        )

# =========================
# UPLOAD BUTTON
# =========================

upload_button = tk.Button(
    window,
    text="Upload Image",
    font=("Arial", 16, "bold"),
    bg="#4CAF50",
    fg="white",
    padx=20,
    pady=10,
    command=upload_image
)

upload_button.pack(pady=20)

# =========================
# EXIT BUTTON
# =========================

exit_button = tk.Button(
    window,
    text="Exit",
    font=("Arial", 16, "bold"),
    bg="red",
    fg="white",
    padx=20,
    pady=10,
    command=window.destroy
)

exit_button.pack(pady=20)

# =========================
# RUN APPLICATION
# =========================

window.mainloop()