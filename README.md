# Image Watermark Remover

- An Image Watermark Remover is an application created in python with tkinter gui and OpenCv library.
- In this application user can select any image with watermark in it and will be able to remove the watermark from that selected image.
- Also user will be shown both the image with watermark and the image without watermark as an output.
- User can also save that snipped image any where on local system by using save command.
- For implementing this used OpenCv library.

![GitHub Repo stars](https://img.shields.io/github/stars/akash-rajak/Image-Watermark-Remover?style=social)
![GitHub Repo forks](https://img.shields.io/github/forks/akash-rajak/Image-Watermark-Remover?style=social)
![GitHub Repo watchers](https://img.shields.io/github/watchers/akash-rajak/Image-Watermark-Remover?style=social)
![GitHub contributors](https://img.shields.io/github/contributors/akash-rajak/Image-Watermark-Remover?style=social)
![GitHub language count](https://img.shields.io/github/languages/count/akash-rajak/Image-Watermark-Remover?style=social)
![GitHub top language](https://img.shields.io/github/languages/top/akash-rajak/Image-Watermark-Remover?style=social)
![GitHub repo file count](https://img.shields.io/github/directory-file-count/akash-rajak/Image-Watermark-Remover?style=social)
![GitHub repo size](https://img.shields.io/github/repo-size/akash-rajak/Image-Watermark-Remover?style=social)
![GitHub issues](https://img.shields.io/github/issues/akash-rajak/Image-Watermark-Remover)
![GitHub closed issues](https://img.shields.io/github/issues-closed/akash-rajak/Image-Watermark-Remover)
![GitHub pull requests](https://img.shields.io/github/issues-pr/akash-rajak/Image-Watermark-Remover)
![GitHub closed pull requests](https://img.shields.io/github/issues-pr-closed/akash-rajak/Image-Watermark-Remover)
![GitHub commit activity](https://img.shields.io/github/commit-activity/t/akash-rajak/Image-Watermark-Remover)
![GitHub commit activity/year](https://img.shields.io/github/commit-activity/y/akash-rajak/Image-Watermark-Remover)
![GitHub commit activity/month](https://img.shields.io/github/commit-activity/m/akash-rajak/Image-Watermark-Remover)
![GitHub commit activity/week](https://img.shields.io/github/commit-activity/w/akash-rajak/Image-Watermark-Remover)
![GitHub last commit](https://img.shields.io/github/last-commit/akash-rajak/Image-Watermark-Remover)
![GitHub Discussions](https://img.shields.io/github/discussions/akash-rajak/Image-Watermark-Remover)
![GitHub license](https://img.shields.io/github/license/akash-rajak/Image-Watermark-Remover)

****

### 📌REQUIREMENTS

- python 3
- cv2 module
- tkinter module
- filedialog from tkinter
- messagebox
- from PIL import Image, ImageTk

****

### 📌使用说明

- 运行 `main.py`，直接进入选择界面，无需 START 窗口。
- 界面支持缩放与拖拽：滚轮缩放，按住左键拖拽平移。
- 按钮功能：`SELECT` 选择图片、`PAINT` 涂抹区域、`APPLY` 应用去水印、`SAVE` 保存图片、`EXIT` 退出。
- 模式选择：
  - `快速模式（适合黑白）`：使用 OTSU 阈值快速生成黑白输出或对涂抹区域阈值填充，适合文档类、黑白背景。
  - `局部涂抹（适合彩色）`：右下角自动修复为主，配合涂抹区域进行局部彩色修复与阈值填充。
- 路径兼容：支持中文/空格路径的读写（基于 `np.fromfile + cv2.imdecode` 与 `cv2.imencode`）。
- 保存：通过保存对话框选择位置与格式（PNG/JPG），支持中文路径。

### 📌Purpose

- This scripts helps user to easily remove the water mark present in the image.

### 📌Compilation Steps

- Install tkinter, PIL, cv2
- After that download the code file, and run image_watermark_remover.py on local system.
- Then the script will start running and user can explore it by selecting any image with watermark in it and removing it.

****

### 📌SCREENSHOTS

![Screenshot 1](Images/1.jpg)
![Screenshot 2](Images/2.jpg)
![Screenshot 3](Images/3.jpg)
![Screenshot 4](Images/4.jpg)
![Screenshot 5](Images/5.jpg)
![Screenshot 6](Images/6.jpg)

****

### 🌟Stargazers Over Time

[![Stargazers repo roster for @akash-rajak/Image-Watermark-Remover](https://reporoster.com/stars/akash-rajak/Image-Watermark-Remover)](https://github.com/akash-rajak/Image-Watermark-Remover/stargazers)
[![Stargazers over time](https://starchart.cc/akash-rajak/Image-Watermark-Remover.svg)](https://starchart.cc/akash-rajak/Image-Watermark-Remover)

****

### 🌟Forkers Over Time

[![Forkers repo roster for @akash-rajak/Image-Watermark-Remover](https://reporoster.com/forks/akash-rajak/Image-Watermark-Remover)](https://github.com/akash-rajak/Image-Watermark-Remover/network/members)

****

### 📌Contributors

<a href="https://github.com/akash-rajak/Image-Watermark-Remover/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=akash-rajak/Image-Watermark-Remover" />
</a>
