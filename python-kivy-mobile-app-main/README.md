# BY YouTube Downloader - Mobile Version

A cross-platform YouTube downloader built with Kivy, designed to work on Android, iOS, and Windows Desktop. This app allows you to download videos and audio from YouTube with an intuitive, mobile-friendly interface.

---

## ✨ Features

- **🎥 Download Videos & Audio** - Choose between video (MP4) and audio (MP3) formats
- **📱 Cross-Platform** - Works on Android, iOS, and Windows Desktop
- **📂 Playlist Support** - Download entire playlists or select custom ranges
- **🖼️ Thumbnail Preview** - See video thumbnails before downloading
- **📊 Quality Selection** - Choose from available resolutions with file size estimates
- **📝 File Renaming** - Customize filenames before download
- **📁 Custom Save Location** - Select where to save your downloads
- **🚀 Progress Tracking** - Real-time download progress with size information
- **🌐 Unicode/Amharic Support** - Full support for international characters and Amharic text
- **🔒 SSL Certificate Handling** - Works on Android with proper certificate management

---

## 📸 Screenshots

*(Coming Soon)*

---

## 🛠️ Technologies Used

- **[Kivy](https://kivy.org/)** - Cross-platform Python GUI framework
- **[Pytubefix](https://github.com/JuanBindez/pytubefix)** - YouTube downloading library (patched fork)
- **Requests** - HTTP requests for thumbnail loading
- **Pillow** - Image processing for thumbnails
- **jnius** - Android Java bridge for permissions and storage access

---

## 📋 Requirements

### For Running
- Python 3.7+
- Kivy 2.0+
- pytubefix
- requests
- pillow
- certifi (recommended for SSL)

### For Building (Android)
- Buildozer
- Android SDK/NDK
- Python-for-Android

---

## 🚀 Installation & Setup

### Quick Start (Development)

```bash
# Clone the repository
git clone https://github.com/yourusername/by-youtube-downloader.git
cd by-youtube-downloader

# Install dependencies
pip install -r requirements.txt

# Run the app
python main.py
```

### Building for Android with Buildozer

1. **Install Buildozer**
```bash
pip install buildozer
```

2. **Initialize Buildozer** (if needed)
```bash
buildozer init
```

3. **Build and Deploy**
```bash
# Build debug APK
buildozer -v android debug

# Deploy to connected device
buildozer -v android debug deploy run
```

The included `buildozer.spec` is pre-configured with all necessary dependencies.

---

## 📱 Android-Specific Features

- **Storage Access Framework (SAF)** - Proper folder selection on Android 10+
- **Media Scanner Integration** - Downloaded videos appear in gallery apps
- **Permission Handling** - Automatic permission requests for storage and network
- **SSL Certificate Management** - Patched SSL context for Android compatibility
- **Cleartext Traffic Support** - Hook system enables HTTP fallback when needed

---

## 🔧 Technical Highlights

### YouTube Protocol Bypass System
The app includes multiple layers of bypass mechanisms to handle YouTube's anti-bot measures:
- PO Token bypass
- BotGuard interception
- User-Agent spoofing
- Client configuration overrides

### SSL Certificate Handling
Android's SSL certificate store is handled through:
- Certifi integration
- Environment variable configuration
- Custom SSL context creation

### Unicode/Amharic Support
Full Unicode support with:
- Bundled Abyssinica SIL font for Amharic
- System font fallbacks
- Proper text rendering across platforms

### Memory Optimization
- Thumbnail resizing and caching
- Efficient stream handling
- Background threading for UI responsiveness

---

## 📁 Project Structure

```
by-youtube-downloader/
├── main.py                 # Main application code
├── hook_cleartext.py       # Android manifest patch for cleartext traffic
├── buildozer.spec          # Buildozer configuration for Android
├── AbyssinicaSIL-Regular.ttf  # Amharic font (optional)
├── by_downloader_config.json  # User configuration (auto-generated)
└── BY Download/            # Default download folder
```

---

## ⚙️ Configuration

### Download Location
- **Android**: `/storage/emulated/0/Download/BY Download/`
- **Other platforms**: `~/BY Download/`

### Settings Storage
User preferences are stored in `by_downloader_config.json`:
- Custom download path
- Last used settings

---

## 🚦 Troubleshooting

### Common Issues

**"SSL certificate verify failed"**
- Ensure `certifi` is installed
- The app includes automatic certificate fallback

**"No module named 'nodejs_wheel'"**
- This is a mock module - ignore, it's part of the bypass system

**"YouTube detected automated access"**
- Wait a few minutes and try again
- Try a different video

**Downloads fail on Android 10+**
- Use the Browse button to select a folder via SAF
- Ensure storage permissions are granted

---

## 📦 Dependencies

```txt
kivy==2.1.0
pytubefix==6.3.1
requests==2.31.0
pillow==10.0.0
certifi==2023.7.22
```

### Android-Specific Dependencies
- `pyjnius`
- `android` (python-for-android)

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## ⚠️ Disclaimer

This tool is for educational purposes only. Downloading copyrighted content may violate YouTube's Terms of Service. Users are responsible for complying with applicable laws and regulations.

---

## 🙏 Acknowledgements

- [Pytubefix](https://github.com/JuanBindez/pytubefix) for the excellent YouTube downloading library
- [Kivy](https://kivy.org) team for the amazing framework
- [Abyssinica SIL](https://scripts.sil.org/cms/scripts/page.php?item_id=AbyssinicaSIL) for the Amharic font

---

## 📞 Contact & Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/by-youtube-downloader/issues)
- **Email**: yifrubehailu412@gmail.com

---

**Made with ❤️ for the community**
