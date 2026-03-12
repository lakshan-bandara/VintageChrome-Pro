# 🌈 VintageChrome-Pro: Historical Image Colorizer

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Model: DeOldify](https://img.shields.io/badge/Model-DeOldify-orange.svg)](https://github.com/jantic/DeOldify)

**VintageChrome-Pro** is a professional-grade image restoration tool that breathes life into historical black and white photographs. Using state-of-the-art Deep Learning models (DeOldify), it intelligently adds realistic colors to vintage photos, making history feel like the present.

---

## 📸 Preview

| Before (B&W) | After (Colorized) |
| :---: | :---: |
| ![Original Image](assets/before.png) | ![Colorized Image](assets/after.png) |

---

## ✨ Features

- **Deep Learning Powered:** Utilizes the advanced `DeOldify` No-GAN architecture for vibrant, realistic results.
- **Automatic Model Setup:** Automatically downloads the required pre-trained weights on the first run.
- **Adjustable Render Factor:** Fine-tune the colorization quality to match the resolution and texture of your specific photo.
- **Cross-Platform:** Works on Windows, macOS, and Linux (CUDA supported for faster processing).
- **Batch-Ready CLI:** Easy to integrate into automation pipelines.

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher.
- NVIDIA GPU (Optional, but recommended for faster rendering).

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/lakshan-bandara/VintageChrome-Pro.git
   cd VintageChrome-Pro
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Usage

To colorize an image, simply run:

```bash
python colorizer.py path/to/your/image.jpg --output colorized_image.png
```

#### Advanced Options:

| Command | Description | Default |
| :--- | :--- | :--- |
| `--render_factor` / `-r` | Adjust resolution/quality (10-45) | `35` |
| `--output` / `-o` | Specify the result filename | `output.png` |

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Developed By

**Lakshan**

If you have any questions or need custom AI solutions, feel free to reach out:

[![WhatsApp](https://img.shields.io/badge/WhatsApp-Contact-25D366?style=for-the-badge&logo=whatsapp&logoColor=white)](https://wa.me/94768855659)

> [!TIP]
> This project was built to showcase the power of Open Source AI in digital restoration. Feel free to star ⭐ the repo if you find it useful!
