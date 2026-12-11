
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk, ImageFilter, ImageOps
import numpy as np

# =====================================
# IMAGELAB - IMAGE PROCESSING PROJECT
# =====================================

root = tk.Tk()
root.title("ImageLab - Linear Algebra Image Processor")
root.geometry("1100x780")
root.minsize(850, 650)
root.configure(bg="#1e1e2e")

original_image = None
processed_image = None
original_photo = None
processed_photo = None


# =====================================
# DISPLAY IMAGES
# =====================================

def display_images():
    global original_photo, processed_photo

    if original_image is None or processed_image is None:
        return

    img1 = original_image.copy()
    img2 = processed_image.copy()

    # Normal preview size
    img1.thumbnail((460, 390))
    img2.thumbnail((460, 390))

    original_photo = ImageTk.PhotoImage(img1)
    processed_photo = ImageTk.PhotoImage(img2)

    original_label.config(image=original_photo, text="")
    processed_label.config(image=processed_photo, text="")


# =====================================
# UPLOAD IMAGE
# =====================================

def upload_image():
    global original_image, processed_image

    file_path = filedialog.askopenfilename(
        title="Select an Image",
        filetypes=[
            ("Image Files", "*.png *.jpg *.jpeg *.bmp"),
            ("All Files", "*.*")
        ]
    )

    if not file_path:
        return

    try:
        image = Image.open(file_path)
        image = ImageOps.exif_transpose(image).convert("RGB")

        original_image = image.copy()
        processed_image = image.copy()

        display_images()
        status_label.config(text="Image uploaded successfully.")

    except Exception as error:
        messagebox.showerror("Error", f"Unable to open image:\n{error}")


# =====================================
# GRAYSCALE
# =====================================

def grayscale_image():
    global processed_image

    if processed_image is None:
        messagebox.showwarning("Warning", "Please upload an image first.")
        return

    image_array = np.array(processed_image)

    red = image_array[:, :, 0]
    green = image_array[:, :, 1]
    blue = image_array[:, :, 2]

    gray = (
        0.299 * red +
        0.587 * green +
        0.114 * blue
    )

    gray = np.clip(gray, 0, 255).astype(np.uint8)

    processed_image = Image.fromarray(gray).convert("RGB")

    display_images()
    status_label.config(text="Grayscale applied successfully.")


# =====================================
# ROTATION
# =====================================

def rotate_image(angle):
    global processed_image

    if processed_image is None:
        messagebox.showwarning("Warning", "Please upload an image first.")
        return

    processed_image = processed_image.rotate(
        angle,
        expand=True
    )

    display_images()
    status_label.config(text=f"Image rotated by {angle} degrees.")


# =====================================
# BLUR FILTER
# =====================================

def blur_image():
    global processed_image

    if processed_image is None:
        messagebox.showwarning("Warning", "Please upload an image first.")
        return

    processed_image = processed_image.filter(
        ImageFilter.GaussianBlur(radius=5)
    )

    display_images()
    status_label.config(text="Gaussian blur applied successfully.")


# =====================================
# MATRIX INFORMATION
# =====================================

def show_matrix_info():
    if original_image is None:
        messagebox.showwarning("Warning", "Please upload an image first.")
        return

    matrix = np.array(original_image)

    height, width, channels = matrix.shape
    first_pixel = matrix[0, 0]
    total_pixels = height * width

    info = (
        "IMAGE MATRIX INFORMATION\n\n"
        f"Image Height: {height} pixels\n"
        f"Image Width: {width} pixels\n"
        f"Channels: {channels}\n"
        f"Matrix Shape: {matrix.shape}\n"
        f"Total Pixels: {total_pixels}\n\n"
        f"First Pixel RGB Values: {first_pixel}"
    )

    messagebox.showinfo("Matrix Information", info)


# =====================================
# ROTATION MATRIX
# =====================================

def show_rotation_matrix():
    info = (
        "ROTATION MATRIX\n\n"
        "General Rotation Matrix:\n\n"
        "[ cos(theta)   -sin(theta) ]\n"
        "[ sin(theta)    cos(theta) ]\n\n"
        "90 Degree Rotation:\n"
        "[ 0  -1 ]\n"
        "[ 1   0 ]\n\n"
        "180 Degree Rotation:\n"
        "[ -1   0 ]\n"
        "[  0  -1 ]\n\n"
        "270 Degree Rotation:\n"
        "[  0   1 ]\n"
        "[ -1   0 ]\n\n"
        "Transformation Formulas:\n"
        "x' = x cos(theta) - y sin(theta)\n"
        "y' = x sin(theta) + y cos(theta)"
    )

    messagebox.showinfo("Rotation Matrix", info)


# =====================================
# RESET IMAGE
# =====================================

def reset_image():
    global processed_image

    if original_image is None:
        messagebox.showwarning("Warning", "Please upload an image first.")
        return

    processed_image = original_image.copy()

    display_images()
    status_label.config(text="Image reset to original.")


# =====================================
# SAVE IMAGE
# =====================================

def save_image():
    if processed_image is None:
        messagebox.showwarning("Warning", "Please upload an image first.")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[
            ("PNG Image", "*.png"),
            ("JPEG Image", "*.jpg"),
            ("All Files", "*.*")
        ]
    )

    if not file_path:
        return

    try:
        processed_image.save(file_path)
        messagebox.showinfo("Success", "Image saved successfully.")
        status_label.config(text="Processed image saved.")

    except Exception as error:
        messagebox.showerror("Error", f"Unable to save image:\n{error}")


# =====================================
# MAIN HEADING
# =====================================

heading = tk.Label(
    root,
    text="ImageLab",
    font=("Arial", 26, "bold"),
    fg="#ffffff",
    bg="#1e1e2e"
)
heading.pack(pady=(8, 2))

subtitle = tk.Label(
    root,
    text="Image Processing Application Using Linear Algebra",
    font=("Arial", 12),
    fg="#cdd6f4",
    bg="#1e1e2e"
)
subtitle.pack(pady=(0, 8))


# =====================================
# UPLOAD BUTTON
# =====================================

upload_button = tk.Button(
    root,
    text="Upload Image",
    command=upload_image,
    font=("Arial", 12, "bold"),
    bg="#89b4fa",
    fg="#11111b",
    padx=20,
    pady=7,
    cursor="hand2"
)
upload_button.pack(pady=6)


# =====================================
# IMAGE PREVIEW AREA
# =====================================

image_frame = tk.Frame(root, bg="#1e1e2e")
image_frame.pack(fill="both", expand=True, padx=15, pady=5)

original_frame = tk.LabelFrame(
    image_frame,
    text="Original Image",
    font=("Arial", 13, "bold"),
    fg="#ffffff",
    bg="#313244",
    labelanchor="n"
)
original_frame.pack(
    side="left",
    fill="both",
    expand=True,
    padx=8,
    pady=4
)

processed_frame = tk.LabelFrame(
    image_frame,
    text="Processed Image",
    font=("Arial", 13, "bold"),
    fg="#ffffff",
    bg="#313244",
    labelanchor="n"
)
processed_frame.pack(
    side="right",
    fill="both",
    expand=True,
    padx=8,
    pady=4
)

original_label = tk.Label(
    original_frame,
    text="Upload an image to preview",
    font=("Arial", 12),
    fg="#cdd6f4",
    bg="#313244"
)
original_label.pack(
    fill="both",
    expand=True,
    padx=5,
    pady=5
)

processed_label = tk.Label(
    processed_frame,
    text="Processed image will appear here",
    font=("Arial", 12),
    fg="#cdd6f4",
    bg="#313244"
)
processed_label.pack(
    fill="both",
    expand=True,
    padx=5,
    pady=5
)


# =====================================
# PROCESSING BUTTONS
# =====================================

button_frame = tk.Frame(root, bg="#1e1e2e")
button_frame.pack(pady=8)

buttons = [
    ("Rotation Matrix", show_rotation_matrix, "#fab387"),
    ("Grayscale", grayscale_image, "#cba6f7"),
    ("Rotate 90°", lambda: rotate_image(90), "#89b4fa"),
    ("Rotate 180°", lambda: rotate_image(180), "#89b4fa"),
    ("Rotate 270°", lambda: rotate_image(270), "#89b4fa"),
    ("Blur", blur_image, "#a6e3a1"),
    ("Matrix Info", show_matrix_info, "#f9e2af"),
    ("Reset", reset_image, "#f38ba8"),
    ("Save Image", save_image, "#94e2d5")
]

for text, command, color in buttons:
    tk.Button(
        button_frame,
        text=text,
        command=command,
        font=("Arial", 9, "bold"),
        bg=color,
        fg="#11111b",
        padx=7,
        pady=7,
        cursor="hand2"
    ).pack(side="left", padx=3, pady=4)


# =====================================
# STATUS BAR
# =====================================

status_label = tk.Label(
    root,
    text="Ready. Please upload an image.",
    font=("Arial", 10),
    fg="#a6e3a1",
    bg="#1e1e2e"
)
status_label.pack(pady=(3, 8))


# =====================================
# RUN APPLICATION
# =====================================

root.mainloop()
