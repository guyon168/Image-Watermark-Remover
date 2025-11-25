
# Image Watermark Remover

# imported necessary library
import tkinter
from tkinter import *
import tkinter as tk
import tkinter.messagebox as mbox
from tkinter import ttk
from tkinter import filedialog
from PIL import ImageTk, Image
import cv2
import numpy as np
import os
import threading





preview_imgtk = None
save_in_progress = False
processed_img = None
processed_pil = None
zoom_scale = 1.0
pan_x = 0
pan_y = 0
dragging = False
drag_start = (0, 0)
processing_in_progress = False
painting_enabled = False
erase_mode = False
brush_radius = 12
paint_mask = None
base_img = None
last_paint_pt = None
WM_ROI_W = 0.20
WM_ROI_H = 0.20
S_THRESH = 40
V_THRESH = 200
INPAINT_RADIUS = 2
EDGE_LOW = 50
EDGE_HIGH = 120
FEATHER = 9
MODE_MAP = {"阈值": "threshold", "局部修复": "roi_inpaint"}
click1 = False
point1 = (0, 0)
def click(event, x, y, flags, params):
    global click1, point1,img
    if event == cv2.EVENT_LBUTTONDOWN:
        # if mousedown, store the x,y position of the mous
        click1 = True
        point1 = (x, y)
    elif event == cv2.EVENT_MOUSEMOVE and click1:
        # when dragging pressed, draw rectangle in image
        img_copy = img.copy()
        cv2.rectangle(img_copy, point1, (x, y), (0, 0, 255), 2)
        cv2.imshow("Image", img_copy)
    elif event == cv2.EVENT_LBUTTONUP:
        # on mouseUp, create subimage
        click1 = False
        sub_img = img[point1[1]:y, point1[0]:x]
        cv2.imshow("Snipped Image", sub_img)


def read_image_unicode(path, flags=cv2.IMREAD_COLOR):
    if not path:
        return None
    if not os.path.isfile(path):
        return None
    data = np.fromfile(path, dtype=np.uint8)
    return cv2.imdecode(data, flags)

# Main Window & Configuration
window1 = tk.Tk() # created a tkinter gui window frame
window1.title("Image Watermark Remover") # title given is "DICTIONARY"
window1.geometry('1000x700')

# top label
start1 = tk.Label(text = "Image Watermark Remover", font=("Arial", 50), fg="magenta") # same way bg
start1.place(relx=0.5, y=10, anchor='n')

# preview canvas
preview_canvas = tk.Canvas(window1, bg="light gray", highlightthickness=0)
preview_canvas.place(relx=0.5, rely=0.45, relwidth=0.9, relheight=0.6, anchor='center')

# top label
sec1 = tk.Label(text = "Select any image with\nWater Mark & Remove it...", font=("Arial", 40), fg="green") # same way bg
sec1.place(relx=0.5, rely=0.8, anchor='center')

mode_var = tk.StringVar(value="阈值")
mode_label = tk.Label(window1, text="模式", font=("Arial", 14), fg="black")
mode_label.place(relx=0.26, rely=0.86, anchor='center')
mode_select = ttk.Combobox(window1, textvariable=mode_var, values=["阈值", "局部修复"], state="readonly", width=12)
mode_select.place(relx=0.35, rely=0.86, anchor='center')

# zoom & pan helpers
def render_preview():
    global preview_imgtk, processed_pil, zoom_scale, pan_x, pan_y, paint_mask
    if processed_pil is None:
        return
    cw = preview_canvas.winfo_width()
    ch = preview_canvas.winfo_height()
    w = max(1, int(processed_pil.width * zoom_scale))
    h = max(1, int(processed_pil.height * zoom_scale))
    resized = processed_pil.resize((w, h), Image.NEAREST)
    if paint_mask is not None:
        m_img = Image.fromarray(paint_mask)
        m_resized = m_img.resize((w, h), Image.NEAREST)
        overlay = Image.new('RGBA', (w, h), (255, 0, 0, 0))
        alpha = m_resized.point(lambda p: 120 if p > 0 else 0)
        overlay.putalpha(alpha)
        base_rgba = resized.convert('RGBA')
        comp = Image.alpha_composite(base_rgba, overlay)
        preview_imgtk = ImageTk.PhotoImage(comp)
    else:
        preview_imgtk = ImageTk.PhotoImage(resized)
    preview_canvas.delete("all")
    preview_canvas.create_image(cw//2 + pan_x, ch//2 + pan_y, image=preview_imgtk, anchor='center')

def zoom_in():
    global zoom_scale
    zoom_scale = min(zoom_scale * 1.1, 10.0)
    render_preview()

def zoom_out():
    global zoom_scale
    zoom_scale = max(zoom_scale / 1.1, 0.1)
    render_preview()

def on_mousewheel(event):
    if event.delta > 0:
        zoom_in()
    else:
        zoom_out()

def canvas_to_img(x, y):
    cw = preview_canvas.winfo_width()
    ch = preview_canvas.winfo_height()
    if processed_pil is None:
        return None
    w = int(processed_pil.width * zoom_scale)
    h = int(processed_pil.height * zoom_scale)
    cx = cw//2 + pan_x
    cy = ch//2 + pan_y
    left = cx - w//2
    top = cy - h//2
    ix = int((x - left) / zoom_scale)
    iy = int((y - top) / zoom_scale)
    if 0 <= ix < processed_pil.width and 0 <= iy < processed_pil.height:
        return ix, iy
    return None

def init_paint_mask():
    global paint_mask
    if processed_img is None:
        return
    if paint_mask is None or paint_mask.shape[:2] != processed_img.shape[:2]:
        paint_mask = np.zeros(processed_img.shape[:2], dtype=np.uint8)

def paint_at(pt):
    if not pt:
        return
    init_paint_mask()
    color = 0 if erase_mode else 255
    cv2.circle(paint_mask, (pt[0], pt[1]), brush_radius, color, -1)
    render_preview()

def start_drag(event):
    global dragging, drag_start, last_paint_pt
    if painting_enabled:
        last_paint_pt = canvas_to_img(event.x, event.y)
        paint_at(last_paint_pt)
        return
    dragging = True
    drag_start = (event.x, event.y)

def on_drag(event):
    global pan_x, pan_y, drag_start, last_paint_pt
    if painting_enabled:
        pt = canvas_to_img(event.x, event.y)
        if pt and last_paint_pt:
            init_paint_mask()
            color = 0 if erase_mode else 255
            cv2.line(paint_mask, (last_paint_pt[0], last_paint_pt[1]), (pt[0], pt[1]), color, brush_radius*2)
            cv2.circle(paint_mask, (pt[0], pt[1]), brush_radius, color, -1)
            last_paint_pt = pt
            render_preview()
        return
    if not dragging:
        return
    dx = event.x - drag_start[0]
    dy = event.y - drag_start[1]
    drag_start = (event.x, event.y)
    pan_x += dx
    pan_y += dy
    render_preview()

def end_drag(event):
    global dragging, last_paint_pt
    dragging = False
    last_paint_pt = None

window1.bind("<MouseWheel>", on_mousewheel)
preview_canvas.bind("<Configure>", lambda e: render_preview())
preview_canvas.bind("<ButtonPress-1>", start_drag)
preview_canvas.bind("<B1-Motion>", on_drag)
preview_canvas.bind("<ButtonRelease-1>", end_drag)

def toggle_paint():
    global painting_enabled
    painting_enabled = not painting_enabled
    try:
        window1.config(cursor="spraycan" if painting_enabled else "")
    except Exception:
        pass

def toggle_erase():
    global erase_mode
    erase_mode = not erase_mode

def clear_mask():
    global paint_mask
    if paint_mask is not None:
        paint_mask[:] = 0
        render_preview()

def apply_inpaint():
    global processed_img, processed_pil, paint_mask
    if paint_mask is None or cv2.countNonZero(paint_mask) == 0:
        return
    ys, xs = np.where(paint_mask > 0)
    y0, y1 = int(np.min(ys)), int(np.max(ys)) + 1
    x0, x1 = int(np.min(xs)), int(np.max(xs)) + 1
    roi = processed_img[y0:y1, x0:x1]
    sub_mask = paint_mask[y0:y1, x0:x1]
    gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
    _, th = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    wm_mask = cv2.bitwise_and(th, sub_mask)
    bg_pixels = roi[wm_mask == 0]
    if bg_pixels.size == 0:
        bg_color = tuple(int(v) for v in np.median(roi.reshape(-1, 3), axis=0))
    else:
        bg_color = tuple(int(v) for v in np.median(bg_pixels.reshape(-1, 3), axis=0))
    filled = roi.copy()
    filled[wm_mask == 255] = bg_color
    alpha = cv2.GaussianBlur(sub_mask, (FEATHER, FEATHER), 0).astype(np.float32) / 255.0
    blended = (filled.astype(np.float32) * alpha[..., None] + roi.astype(np.float32) * (1.0 - alpha[..., None]))
    blended = np.clip(blended, 0, 255).astype(np.uint8)
    processed_img[y0:y1, x0:x1] = blended
    processed_pil = Image.fromarray(cv2.cvtColor(processed_img, cv2.COLOR_BGR2RGB))
    paint_mask = np.zeros_like(paint_mask)
    render_preview()

def finish_processing():
    global processing_in_progress
    processing_in_progress = False
    try:
        selectb.config(state="normal")
    except Exception:
        pass
    window1.config(cursor="")

def process_image_worker(filename):
    img = read_image_unicode(filename, cv2.IMREAD_COLOR)
    if img is None or img.size == 0:
        window1.after(0, lambda: (mbox.showerror("Open Image Failed", "无法打开所选文件"), finish_processing()))
        return
    mode_key = MODE_MAP.get(mode_var.get(), "threshold")
    if mode_key == "threshold":
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        result = cv2.cvtColor(thresh, cv2.COLOR_GRAY2BGR)
    else:
        h, w = img.shape[:2]
        rw = int(max(1, w * WM_ROI_W))
        rh = int(max(1, h * WM_ROI_H))
        rx = w - rw
        ry = h - rh
        roi = img[ry:h, rx:w]
        hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)
        s = hsv[:, :, 1]
        v = hsv[:, :, 2]
        mask_roi = np.zeros((rh, rw), dtype=np.uint8)
        mask_roi[(s < S_THRESH) & (v > V_THRESH)] = 255
        gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
        _, m2 = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        mask_roi = cv2.bitwise_and(mask_roi, m2)
        kernel = np.ones((3,3), np.uint8)
        mask_roi = cv2.morphologyEx(mask_roi, cv2.MORPH_OPEN, kernel, iterations=1)
        cov = cv2.countNonZero(mask_roi) / mask_roi.size
        if cov > 0.15:
            mask_roi = cv2.erode(mask_roi, kernel, iterations=1)
        if cov < 0.0005:
            result = img
        else:
            mask_full = np.zeros((h, w), dtype=np.uint8)
            mask_full[ry:h, rx:w] = mask_roi
            result = cv2.inpaint(img, mask_full, INPAINT_RADIUS, cv2.INPAINT_TELEA)
    def apply():
        global processed_img, processed_pil, zoom_scale, pan_x, pan_y, paint_mask
        processed_img = result
        processed_pil = Image.fromarray(cv2.cvtColor(result, cv2.COLOR_BGR2RGB))
        paint_mask = np.zeros(processed_img.shape[:2], dtype=np.uint8)
        zoom_scale = 1.0
        pan_x = 0
        pan_y = 0
        render_preview()
        finish_processing()
    window1.after(0, apply)

def open_img():
    global processing_in_progress
    if processing_in_progress:
        return
    filename = filedialog.askopenfilename(title="Select file")
    if not filename:
        return
    processing_in_progress = True
    try:
        selectb.config(state="disabled")
    except Exception:
        pass
    window1.config(cursor="watch")
    threading.Thread(target=process_image_worker, args=(filename,), daemon=True).start()

# Select Button
selectb=Button(window1, text="SELECT",command=open_img,  font=("Arial", 25), bg = "light green", fg = "blue")
selectb.place(relx=0.2, rely=0.92, anchor='center')

def save_img():
    global processed_img, save_in_progress
    if save_in_progress:
        return
    save_in_progress = True
    if processed_img is None:
        mbox.showwarning("Save Image", "请先选择并生成去水印后的图片")
        save_in_progress = False
        return
    try:
        saveb.config(state="disabled")
    except Exception:
        pass
    save_path = filedialog.asksaveasfilename(title="保存去水印后的图片", defaultextension=".png",
                                             filetypes=[("PNG Image", "*.png"), ("JPEG Image", "*.jpg *.jpeg"), ("All Files", "*.*")])
    if not save_path:
        try:
            saveb.config(state="normal")
        except Exception:
            pass
        save_in_progress = False
        return
    ext = os.path.splitext(save_path)[1].lower()
    fmt = ".png" if ext == ".png" else ".jpg"
    ok, buf = cv2.imencode(fmt, processed_img)
    if not ok:
        mbox.showerror("Save Image", "编码失败，无法保存")
    else:
        try:
            with open(save_path, "wb") as f:
                f.write(buf.tobytes())
            mbox.showinfo("Save Image", f"已保存到：\n{save_path}")
        except Exception:
            mbox.showerror("Save Image", "保存失败")
    try:
        saveb.config(state="normal")
    except Exception:
        pass
    save_in_progress = False

# Save Button
saveb=Button(window1, text="SAVE",command=save_img,  font=("Arial", 25), bg = "light blue", fg = "blue")
saveb.place(relx=0.65, rely=0.92, anchor='center')

# Paint Controls
paintb=Button(window1, text="PAINT", command=toggle_paint, font=("Arial", 20), bg="white", fg="black")
paintb.place(relx=0.38, rely=0.92, anchor='center')
applyb=Button(window1, text="APPLY", command=apply_inpaint, font=("Arial", 20), bg="white", fg="black")
applyb.place(relx=0.5, rely=0.92, anchor='center')

# Zoom Buttons
zoom_out_b=Button(window1, text="-", command=zoom_out, font=("Arial", 20), bg="white", fg="black")
zoom_out_b.place(relx=0.46, rely=0.86, anchor='center')
zoom_in_b=Button(window1, text="+", command=zoom_in, font=("Arial", 20), bg="white", fg="black")
zoom_in_b.place(relx=0.58, rely=0.86, anchor='center')

def exit_win1():
    if mbox.askokcancel("Exit", "Do you want to exit?"):
        window1.destroy()

# exit Button
exitb=Button(window1, text="EXIT",command=exit_win1,  font=("Arial", 25), bg = "red", fg = "blue")
exitb.place(relx=0.8, rely=0.92, anchor='center')

window1.protocol("WM_DELETE_WINDOW", exit_win1)
window1.mainloop()

# videoGUI(window1)
