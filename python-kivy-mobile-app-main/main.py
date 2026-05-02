"""
BY YouTube Downloader - Mobile Version (Kivy)
Compatible with Android, iOS, and Windows Desktop
"""

import sys
from unittest.mock import MagicMock
# CRITICAL MOCK: Trick system into thinking nodejs_wheel exists before any other imports
mock_node = MagicMock()
# Add comprehensive attributes to prevent any AttributeError
mock_node.executable = MagicMock()
mock_node.executable.ROOT_DIR = "/tmp"
mock_node.__version__ = "1.0.0"
mock_node.__file__ = "/mock/path/nodejs_wheel/__init__.py"
mock_node.__path__ = ["/mock/path/nodejs_wheel"]
mock_node.__name__ = "nodejs_wheel"
mock_node.__package__ = "nodejs_wheel"

# Add common submodules and functions that might be accessed
mock_node.find_executable = MagicMock(return_value="/mock/node")
mock_node.run = MagicMock()
mock_node.install = MagicMock()
mock_node.uninstall = MagicMock()

# Create mock for executable submodule with more attributes
mock_executable = MagicMock()
mock_executable.__version__ = "1.0.0"
mock_executable.__file__ = "/mock/path/nodejs_wheel/executable.py"
mock_executable.__name__ = "nodejs_wheel.executable"
mock_executable.__package__ = "nodejs_wheel"
mock_executable.node_path = "/mock/node"
mock_executable.npm_path = "/mock/npm"

# CRITICAL MOCK: charset_normalizer architecture mismatch fix
mock_charset = MagicMock()
mock_charset.__version__ = "3.3.2"
mock_charset.__file__ = "/mock/path/charset_normalizer/__init__.py"
mock_charset.__name__ = "charset_normalizer"
mock_charset.__package__ = "charset_normalizer"
mock_charset.__path__ = ["/mock/path/charset_normalizer"]

# Mock the md module that's causing the architecture issue
mock_md = MagicMock()
mock_md.__version__ = "3.3.2"
mock_md.__file__ = "/mock/path/charset_normalizer/md.py"
mock_md.__name__ = "charset_normalizer.md"
mock_md.__package__ = "charset_normalizer"

# Mock common charset_normalizer functions
mock_charset.CharsetDetector = MagicMock()
mock_charset.CharsetMatches = MagicMock()
mock_charset.detect = MagicMock(return_value={"encoding": "utf-8", "confidence": 0.99})
mock_charset.from_bytes = MagicMock(return_value={"encoding": "utf-8", "confidence": 0.99})

# CRITICAL MOCK: aiosignal for aiohttp compatibility
mock_aiosignal = MagicMock()
mock_aiosignal.__version__ = "1.3.1"
mock_aiosignal.__file__ = "/mock/path/aiosignal/__init__.py"
mock_aiosignal.__name__ = "aiosignal"
mock_aiosignal.__package__ = "aiosignal"
mock_aiosignal.__path__ = ["/mock/path/aiosignal"]

# Mock common aiosignal functions and classes
mock_aiosignal.Signal = MagicMock()
mock_aiosignal.signal = MagicMock(return_value=MagicMock())

# Register the complete mock modules
sys.modules["nodejs_wheel"] = mock_node
sys.modules["nodejs_wheel.executable"] = mock_executable
sys.modules["charset_normalizer"] = mock_charset
sys.modules["charset_normalizer.md"] = mock_md
sys.modules["aiosignal"] = mock_aiosignal

import os
import re
import threading
import ssl
import traceback

# --- SSL Force Patch for Android ---
ssl._create_default_https_context = ssl._create_unverified_context

# --- SSL & Pytubefix Patch: Bypass PO Token terminal input which causes EOFError on Android ---
try:
    from pytubefix.innertube import InnerTube
    InnerTube._default_po_token_verifier = lambda *args, **kwargs: None
    print("DEBUG: PO Token bypass applied successfully")
except Exception as e:
    print(f"DEBUG: Failed to apply PO Token bypass: {e}")

# --- COMPREHENSIVE YOUTUBE PROTOCOL BYPASS SYSTEM ---
try:
    # Method 1: Direct poToken system bypass
    import pytubefix
    if hasattr(pytubefix, 'po_token'):
        pytubefix.po_token.use_po_token = False
        print("DEBUG: Direct poToken bypass applied")
    
    # Method 2: InnerTube comprehensive bypass
    from pytubefix.innertube import InnerTube
    if hasattr(InnerTube, '_default_po_token_verifier'):
        InnerTube._default_po_token_verifier = lambda *args, **kwargs: None
    if hasattr(InnerTube, 'po_token_verifier'):
        InnerTube.po_token_verifier = lambda *args, **kwargs: None
    if hasattr(InnerTube, '_generate_po_token'):
        InnerTube._generate_po_token = lambda *args, **kwargs: None
    print("DEBUG: InnerTube comprehensive bypass applied")
    
    # Method 3: BotGuard bypass (prevents Node.js requirement)
    from pytubefix import jsinterp
    if hasattr(jsinterp, 'JSInterpreter'):
        original_run = jsinterp.JSInterpreter.run
        def patched_run(self, func_name, *args, **kwargs):
            if func_name in ['generatePoToken', 'botguard', 'invokeBotGuard']:
                return None
            return original_run(self, func_name, *args, **kwargs)
        jsinterp.JSInterpreter.run = patched_run
        print("DEBUG: BotGuard bypass applied")
    
    # Method 3.5: Additional BotGuard bypass for different attribute names
    if hasattr(jsinterp, 'JSInterpreter') and hasattr(jsinterp.JSInterpreter, 'call_function'):
        original_call = jsinterp.JSInterpreter.call_function
        def patched_call(self, func_name, *args, **kwargs):
            if func_name in ['generatePoToken', 'botguard', 'invokeBotGuard']:
                return None
            return original_call(self, func_name, *args, **kwargs)
        jsinterp.JSInterpreter.call_function = patched_call
        print("DEBUG: Additional BotGuard bypass applied")
    
    # Method 4: Network request bypass for poToken generation
    import urllib3
    if hasattr(urllib3, 'PoolManager'):
        original_request = urllib3.PoolManager.request
        def patched_request(self, method, url, *args, **kwargs):
            if 'poToken' in str(url) or 'botguard' in str(url):
                return urllib3.response.HTTPResponse()
            return original_request(self, method, url, *args, **kwargs)
        urllib3.PoolManager.request = patched_request
        print("DEBUG: Network poToken bypass applied")
    
    # Method 5: Headers and User-Agent spoofing to prevent bot detection
    try:
        import urllib.request
        original_request = urllib.request.Request
        def patched_request(url, data=None, headers={}, origin_req_host=None, unverifiable=False, method=None):
            # Add realistic browser headers to prevent bot detection
            spoofed_headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
                'Accept-Language': 'en-US,en;q=0.5',
                'Accept-Encoding': 'gzip, deflate, br',
                'DNT': '1',
                'Connection': 'keep-alive',
                'Upgrade-Insecure-Requests': '1',
                'Sec-Fetch-Dest': 'document',
                'Sec-Fetch-Mode': 'navigate',
                'Sec-Fetch-Site': 'none',
                'Sec-Fetch-User': '?1',
                'Cache-Control': 'max-age=0'
            }
            spoofed_headers.update(headers)
            return original_request(url, data, spoofed_headers, origin_req_host, unverifiable, method)
        urllib.request.Request = patched_request
        print("DEBUG: User-Agent spoofing applied")
    except Exception as e:
        print(f"DEBUG: User-Agent spoofing failed: {e}")
    
    # Method 6: requests library headers spoofing
    try:
        import requests
        original_get = requests.get
        def patched_get(url, headers=None, **kwargs):
            spoofed_headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
                'Accept-Language': 'en-US,en;q=0.5',
                'Accept-Encoding': 'gzip, deflate, br',
                'DNT': '1',
                'Connection': 'keep-alive',
                'Upgrade-Insecure-Requests': '1'
            }
            if headers:
                spoofed_headers.update(headers)
            return original_get(url, headers=spoofed_headers, **kwargs)
        requests.get = patched_get
        print("DEBUG: Requests headers spoofing applied")
    except Exception as e:
        print(f"DEBUG: Requests headers spoofing failed: {e}")
    
    # Method 7: Direct pytubefix inner tube API bypass
    try:
        from pytubefix.innertube import InnerTube
        original_send = InnerTube._send
        def patched_send(self, endpoint, query, data=None):
            # Add bot detection bypass headers
            if hasattr(self, '_session') and hasattr(self._session, 'headers'):
                self._session.headers.update({
                    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                    'X-YouTube-Client-Name': '3',
                    'X-YouTube-Client-Version': '17.33.34',
                    'X-YouTube-Device': 'MOBILE',
                    'X-YouTube-Client-Screen-Resolution': '1080x2340'
                })
            return original_send(self, endpoint, query, data)
        InnerTube._send = patched_send
        print("DEBUG: InnerTube API bypass applied")
    except Exception as e:
        print(f"DEBUG: InnerTube API bypass failed: {e}")
        
except Exception as e:
    print(f"DEBUG: Some bypass methods failed: {e}")

# --- ENHANCED CLIENT CONFIGURATION FOR MAXIMUM COMPATIBILITY ---
# Set global defaults for pytubefix to prevent poToken issues
try:
    import pytubefix
    # Override client defaults to avoid poToken requirement
    if hasattr(pytubefix, 'YouTube'):
        original_init = pytubefix.YouTube.__init__
        def patched_init(self, *args, **kwargs):
            # Force poToken to False regardless of input
            kwargs['use_po_token'] = False
            # Force OAuth to False to prevent login prompts
            kwargs['use_oauth'] = False
            kwargs['allow_oauth_cache'] = False
            return original_init(self, *args, **kwargs)
        pytubefix.YouTube.__init__ = patched_init
        print("DEBUG: YouTube constructor bypass applied")
    
    if hasattr(pytubefix, 'Playlist'):
        original_playlist_init = pytubefix.Playlist.__init__
        def patched_playlist_init(self, *args, **kwargs):
            kwargs['use_po_token'] = False
            kwargs['use_oauth'] = False
            kwargs['allow_oauth_cache'] = False
            return original_playlist_init(self, *args, **kwargs)
        pytubefix.Playlist.__init__ = patched_playlist_init
        print("DEBUG: Playlist constructor bypass applied")
        
except Exception as e:
    print(f"DEBUG: Client configuration bypass failed: {e}")

# --- CRITICAL: Fix SSL/HTTPS on Android before any network imports ---
# Many Android ROMs ship without a standard CA bundle wired to Python's ssl.
# We wire both environment variables (for requests/urllib3) and ssl.create_default_context
# to use certifi when available so that pytubefix/urllib can validate HTTPS certificates.


# --- CRITICAL: Fix SSL/HTTPS on Android ---
try:
    # በመጀመሪያ ፋይሉ ካለበት ፎልደር ጋር መፈለግ
    _base_path = os.path.dirname(__file__)
    _cert_path = os.path.join(_base_path, 'cacert.pem')

    # ፋይሉ ከሌለ በ certifi ጥቅል ውስጥ መፈለግ
    if not os.path.exists(_cert_path):
        try:
            import certifi
            _cert_path = certifi.where()
        except ImportError:
            pass

    if os.path.exists(_cert_path):
        os.environ["SSL_CERT_FILE"] = _cert_path
        os.environ["REQUESTS_CA_BUNDLE"] = _cert_path
        
        # ለ pytubefix እና urllib የሚረዳ patch
        context = ssl.create_default_context(cafile=_cert_path)
        ssl._create_default_https_context = lambda: context
        
        # ለ ssl.create_default_context ቋሚ ማስተካከያ
        _orig_create_default_context = ssl.create_default_context
        def _certifi_default_context(*args, **kwargs):
            if "cafile" not in kwargs:
                kwargs["cafile"] = _cert_path
            return _orig_create_default_context(*args, **kwargs)
        ssl.create_default_context = _certifi_default_context
    else:
        # ፋይሉ ጨርሶ ካልተገኘ (ለደህንነት ሲባል ያለ ማረጋገጫ እንዲሰራ)
        ssl._create_default_https_context = ssl._create_unverified_context
        
except Exception as e:
    print(f"SSL setup error: {e}")

from kivy.config import Config

# Configure before importing other kivy modules
# Use only the system keyboard (no Kivy multi keyboard overlay).
Config.set('kivy', 'keyboard_mode', 'system')
# On Android, let the system handle window sizing - fixed sizes can cause crashes
from kivy.utils import platform, get_color_from_hex
if platform != 'android':
    Config.set('graphics', 'resizable', True)
    Config.set('graphics', 'width', '480')  # Increased width
    Config.set('graphics', 'height', '800')  # Increased height

from kivy.app import App
from kivy.animation import Animation
from kivy.clock import Clock
from kivy.core.clipboard import Clipboard
from kivy.core.text import LabelBase, DEFAULT_FONT
from kivy.core.window import Window
from kivy.lang import Builder
from kivy.metrics import dp, sp
from kivy.properties import (
    StringProperty, NumericProperty, BooleanProperty, 
    ListProperty, ObjectProperty, DictProperty
)
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.image import Image as KivyImage
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.progressbar import ProgressBar
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput
from kivy.uix.togglebutton import ToggleButton
from kivy.uix.spinner import Spinner
from kivy.uix.filechooser import FileChooserListView
from kivy.graphics import Color, Rectangle, RoundedRectangle, Line, Triangle
from kivy.storage.jsonstore import JsonStore
from kivy.core.text import Label as CoreLabel

# Register Amharic/Unicode font support (with bundled font + safe fallbacks)
def register_amharic_font():
    """Try to register Amharic font from bundled .ttf, then fall back to system fonts. Never raises."""
    try:
        if platform == 'android':
            base_dir = os.getcwd()
        elif hasattr(sys, 'frozen') or hasattr(sys, '_MEIPASS'):
            base_dir = getattr(sys, '_MEIPASS', os.path.dirname(sys.executable))
        else:
            try:
                base_dir = os.path.dirname(os.path.abspath(__file__))
            except (NameError, AttributeError):
                base_dir = os.path.dirname(os.path.abspath(sys.argv[0])) if sys.argv else os.getcwd()
    except Exception:
        base_dir = os.getcwd()

    for font_path in [
        os.path.join(base_dir, 'AbyssinicaSIL-Regular.ttf'),
        os.path.join(base_dir, 'fonts', 'AbyssinicaSIL-Regular.ttf'),
    ]:
        try:
            if font_path and os.path.exists(font_path):
                LabelBase.register(name='Amharic', fn_regular=font_path)
                return
        except Exception:
            continue

    try:
        if platform == 'android':
            system_font = '/system/fonts/NotoSansEthiopic-Regular.ttf'
            if os.path.exists(system_font):
                LabelBase.register(name='Amharic', fn_regular=system_font)
        elif platform == 'win':
            for fp in ['C:/Windows/Fonts/ebrima.ttf', 'C:/Windows/Fonts/Nirmala.ttf']:
                if os.path.exists(fp):
                    LabelBase.register(name='Amharic', fn_regular=fp)
                    break
        else:
            for fp in ['/usr/share/fonts/truetype/noto/NotoSansEthiopic-Regular.ttf',
                       '/System/Library/Fonts/Supplemental/Arial Unicode.ttf']:
                if os.path.exists(fp):
                    LabelBase.register(name='Amharic', fn_regular=fp)
                    break
    except Exception:
        pass


try:
    register_amharic_font()
except Exception:
    pass

# Third-party imports with error handling
try:
    import requests
except ImportError as e:
    print(f"ERROR: Failed to import requests: {e}")
    requests = None

try:
    from io import BytesIO
except ImportError as e:
    print(f"ERROR: Failed to import BytesIO: {e}")
    BytesIO = None

try:
    from pytubefix import YouTube, Playlist
except ImportError as e:
    print(f"ERROR: Failed to import pytubefix: {e}")
    YouTube = None
    Playlist = None

try:
    from urllib.parse import urlparse, parse_qs
except ImportError as e:
    print(f"ERROR: Failed to import urllib.parse: {e}")
    urlparse = None
    parse_qs = None

try:
    from PIL import Image as PILImage
    # Pillow version compatibility for resampling constant
    try:
        # Newer Pillow (>= 9.1) exposes Image.Resampling.LANCZOS
        RESAMPLE_LANCZOS = PILImage.Resampling.LANCZOS  # type: ignore[attr-defined]
    except AttributeError:
        # Older Pillow exposes LANCZOS or ANTIALIAS directly on Image
        RESAMPLE_LANCZOS = getattr(PILImage, "LANCZOS", getattr(PILImage, "ANTIALIAS", None))
except ImportError as e:
    print(f"ERROR: Failed to import PIL: {e}")
    PILImage = None
    RESAMPLE_LANCZOS = None

# Platform-specific imports
if platform == 'android':
    try:
        from android.permissions import request_permissions, Permission
        from android.storage import primary_external_storage_path, app_storage_path
    except:
        pass

# Constants
APP_NAME = "BY Downloader"
# Default subfolder name for non-Android platforms.
# On Android, we use an absolute path: /storage/emulated/0/BY Download
DEFAULT_DOWNLOAD_FOLDER_NAME = "BY Download"
THUMBNAIL_SIZE = (320, 180)  # 16:9 aspect ratio

# Color Palette (Modern Dark Theme)
# Note: these are used across the app; keep names stable.
BG_PRIMARY = '#0B1220'     # App background
BG_SECONDARY = '#121A2A'   # Surface / cards
BG_TERTIARY = '#1A2336'    # Elevated surface
TEXT_PRIMARY = '#EAF0FF'
TEXT_SECONDARY = '#A9B4CC'
# Ethiopian-inspired accents (tasteful, not distracting):
# - Primary actions: vibrant green
# - Highlights/focus: golden yellow
# - Errors: red (already used elsewhere)
ACCENT_COLOR = '#1DB954'      # vibrant green
ACCENT_HOVER = '#2EE36A'      # lighter green for pressed
HIGHLIGHT_COLOR = '#F2C94C'   # golden yellow
BORDER_COLOR = '#2A3651'
ERROR_COLOR = '#E11D2E'       # Ethiopian-flag-inspired red (reserved for errors)
SUCCESS_COLOR = '#1DB954'

def _rgba(hex_color: str, alpha: float = 1.0):
    c = get_color_from_hex(hex_color)
    c[3] = alpha
    return c


class UnicodeLabel(Label):
    """Label with Unicode/Amharic support"""
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Try to use Amharic font if registered, otherwise use default with Unicode support
        try:
            if hasattr(LabelBase, '_fonts') and 'Amharic' in LabelBase._fonts:
                self.font_name = 'Amharic'
        except (AttributeError, KeyError):
            pass  # Use default font
        # Ensure text rendering supports Unicode
        self.text_size = (None, None)
        self.halign = 'left'
        self.valign = 'middle'
        self.markup = False  # Avoid markup parsing issues that can cause ? rendering


class CustomTextInput(TextInput):
    """Custom styled text input with modern appearance"""
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # We'll draw our own rounded background; disable default images.
        self.background_normal = ''
        self.background_active = ''
        self.background_color = [0, 0, 0, 0]

        # Force high-contrast text (users reported low visibility).
        self.foreground_color = _rgba('#FFFFFF', 1.0)
        self.cursor_color = _rgba(ACCENT_COLOR)
        # Brighter placeholder for readability (still visually distinct).
        self.hint_text_color = _rgba('#FFFFFF', 0.70)
        # Ensure readability + selection contrast across platforms
        self.selection_color = _rgba(ACCENT_COLOR, 0.35)
        self.selection_text_color = _rgba('#FFFFFF', 1.0)

        self.padding = [dp(10), dp(9)]
        self.size_hint_y = None
        self.height = dp(40)
        self.font_size = sp(12)
        self.write_tab = False

        self._radius = dp(12)
        
        # Add focus styling
        self.bind(focus=self.on_focus_change)
        self.bind(pos=self._update_canvas, size=self._update_canvas)
        
        with self.canvas.before:
            # Subtle shadow
            self._shadow_color = Color(*_rgba('#000000', 0.25))
            self._shadow = RoundedRectangle(pos=(self.x, self.y - dp(2)), size=self.size, radius=[self._radius])
            # Surface
            self._bg_color = Color(*_rgba(BG_TERTIARY, 1))
            self._bg = RoundedRectangle(pos=self.pos, size=self.size, radius=[self._radius])
            # Border
            self._border_color = Color(*_rgba(BORDER_COLOR, 1))
            self._border = Line(rounded_rectangle=(self.x, self.y, self.width, self.height, self._radius), width=1.0)
        
        # Use Amharic font if explicitly registered and available
        try:
            if hasattr(LabelBase, '_fonts') and 'Amharic' in LabelBase._fonts:
                self.font_name = 'Amharic'
        except (AttributeError, KeyError):
            pass  # Fall back to Kivy default font

    def on_focus_change(self, instance, focused):
        """Change appearance when focused"""
        if focused:
            self._bg_color.rgba = _rgba('#1E2A44', 1)
            # Golden focus ring feels premium + Ethiopian-inspired
            self._border_color.rgba = _rgba(HIGHLIGHT_COLOR, 0.95)
        else:
            self._bg_color.rgba = _rgba(BG_TERTIARY, 1)
            self._border_color.rgba = _rgba(BORDER_COLOR, 1)

    def _update_canvas(self, *args):
        r = self._radius
        self._shadow.pos = (self.x, self.y - dp(2))
        self._shadow.size = self.size
        self._bg.pos = self.pos
        self._bg.size = self.size
        self._border.rounded_rectangle = (self.x, self.y, self.width, self.height, r)

class CustomButton(Button):
    """Custom styled button with modern appearance"""
    def __init__(self, outline=False, **kwargs):
        super().__init__(**kwargs)
        self.background_normal = ''
        self.background_down = ''
        self.background_color = [0, 0, 0, 0]  # we draw our own

        self.outline = outline
        self.color = _rgba(TEXT_PRIMARY)
        self.font_size = sp(11)
        self.size_hint_y = None
        self.height = dp(34)
        self.padding = (dp(12), 0)
        self.bold = True

        self._radius = dp(12)
        self._bg_hex = ACCENT_COLOR if not outline else BG_TERTIARY
        self._pressed = False

        self.bind(pos=self._update_canvas, size=self._update_canvas)
        self.bind(state=self._on_state)
        self.bind(disabled=self._on_disabled)

        with self.canvas.before:
            # Shadow (only for filled buttons)
            self._shadow_color = Color(*_rgba('#000000', 0.22 if not outline else 0.0))
            self._shadow = RoundedRectangle(pos=(self.x, self.y - dp(2)), size=self.size, radius=[self._radius])
            # Background
            self._bg_color = Color(*_rgba(self._bg_hex, 1.0))
            self._bg = RoundedRectangle(pos=self.pos, size=self.size, radius=[self._radius])
            # Border (for outline + subtle for filled)
            self._border_color = Color(*_rgba(ACCENT_COLOR if outline else BORDER_COLOR, 1.0 if outline else 0.8))
            self._border = Line(rounded_rectangle=(self.x, self.y, self.width, self.height, self._radius), width=1.2 if outline else 1.0)
        
        # Use Amharic font if explicitly registered and available
        try:
            if hasattr(LabelBase, '_fonts') and 'Amharic' in LabelBase._fonts:
                self.font_name = 'Amharic'
        except (AttributeError, KeyError):
            pass  # Fall back to Kivy default font
    
    def _update_canvas(self, *args):
        r = self._radius
        self._shadow.pos = (self.x, self.y - dp(2))
        self._shadow.size = self.size
        self._bg.pos = self.pos
        self._bg.size = self.size
        self._border.rounded_rectangle = (self.x, self.y, self.width, self.height, r)

    def _set_visual_state(self, *, pressed: bool):
        if self.disabled:
            return

        if self.outline:
            # Tonal/outline button
            bg = '#1A2336' if not pressed else '#223052'
            border = ACCENT_COLOR if pressed else BORDER_COLOR
            self._bg_color.rgba = _rgba(bg, 1.0)
            self._border_color.rgba = _rgba(border, 1.0)
            self.color = _rgba(TEXT_PRIMARY)
        else:
            # Filled primary
            bg = ACCENT_HOVER if pressed else ACCENT_COLOR
            self._bg_color.rgba = _rgba(bg, 1.0)
            self._border_color.rgba = _rgba('#000000', 0.0)  # clean edge
            self.color = _rgba('#FFFFFF', 1.0)

    def _on_state(self, *_):
        pressed = (self.state == 'down')
        self._pressed = pressed
        # Small "lift" animation for polish
        if not self.outline:
            target_y = (self.y + dp(1)) if pressed else self.y
            Animation.cancel_all(self, 'y')
            Animation(y=target_y, d=0.06, t='out_quad').start(self)
        self._set_visual_state(pressed=pressed)

    def _on_disabled(self, *_):
        if self.disabled:
            self._bg_color.rgba = _rgba('#2A3651', 0.6)
            self._border_color.rgba = _rgba('#2A3651', 0.6)
            self._shadow_color.rgba = _rgba('#000000', 0.0)
            self.color = _rgba(TEXT_SECONDARY, 0.8)
        else:
            self._shadow_color.rgba = _rgba('#000000', 0.22 if not self.outline else 0.0)
            self._set_visual_state(pressed=self._pressed)


class CustomToggleButton(ToggleButton):
    """Modern segmented toggle button with rounded corners and states."""
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.background_normal = ''
        self.background_down = ''
        self.background_color = [0, 0, 0, 0]
        self.color = _rgba(TEXT_PRIMARY)
        self.font_size = sp(12)
        self.bold = True
        self.size_hint_y = None
        self.height = dp(34)
        self._radius = dp(12)

        self.bind(pos=self._update_canvas, size=self._update_canvas, state=self._update_state, disabled=self._update_state)

        with self.canvas.before:
            self._bg_color = Color(*_rgba(BG_TERTIARY, 1))
            self._bg = RoundedRectangle(pos=self.pos, size=self.size, radius=[self._radius])
            self._border_color = Color(*_rgba(BORDER_COLOR, 1))
            self._border = Line(rounded_rectangle=(self.x, self.y, self.width, self.height, self._radius), width=1.0)

        self._update_state()

    def _update_canvas(self, *args):
        r = self._radius
        self._bg.pos = self.pos
        self._bg.size = self.size
        self._border.rounded_rectangle = (self.x, self.y, self.width, self.height, r)

    def _update_state(self, *args):
        if self.disabled:
            self._bg_color.rgba = _rgba('#2A3651', 0.5)
            self._border_color.rgba = _rgba('#2A3651', 0.5)
            self.color = _rgba(TEXT_SECONDARY, 0.8)
            return

        if self.state == 'down':
            self._bg_color.rgba = _rgba('#1E2A44', 1.0)
            self._border_color.rgba = _rgba(HIGHLIGHT_COLOR, 0.95)
            self.color = _rgba('#FFFFFF', 1.0)
        else:
            self._bg_color.rgba = _rgba(BG_TERTIARY, 1.0)
            self._border_color.rgba = _rgba(BORDER_COLOR, 1.0)
            self.color = _rgba(TEXT_PRIMARY, 0.95)


class ThumbnailImage(KivyImage):
    """Custom image widget for thumbnail with appropriate size for mobile screens"""
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Use fit_mode instead of deprecated keep_ratio/allow_stretch
        # 'contain' preserves aspect ratio inside the widget bounds.
        self.fit_mode = 'contain'
        self.size_hint = (None, None)
        self.size = (dp(168), dp(94))  # Slightly larger, modern preview (16:9)
        self.mipmap = True

        self._radius = dp(14)
        self.bind(pos=self._update_canvas, size=self._update_canvas)
        self.bind(source=self._update_placeholder_visibility, texture=self._update_placeholder_visibility)

        with self.canvas.before:
            # Soft shadow + card surface behind the image
            self._shadow_color = Color(*_rgba('#000000', 0.28))
            self._shadow = RoundedRectangle(pos=(self.x, self.y - dp(2)), size=self.size, radius=[self._radius])

            # Slightly calmer surface so the image/placeholder feels "embedded"
            self._card_color = Color(*_rgba(BG_SECONDARY, 1.0))
            self._card = RoundedRectangle(pos=self.pos, size=self.size, radius=[self._radius])

            # Professional border with a whisper of highlight
            self._border_color = Color(*_rgba(BORDER_COLOR, 1.0))
            self._border = Line(rounded_rectangle=(self.x, self.y, self.width, self.height, self._radius), width=1.1)

        with self.canvas.after:
            # Placeholder visuals (shown only when no texture is loaded)
            self._ph_bg_color = Color(*_rgba(BG_TERTIARY, 1.0))
            self._ph_bg = RoundedRectangle(pos=self.pos, size=self.size, radius=[self._radius])

            # Subtle inner stroke for depth
            self._ph_stroke_color = Color(*_rgba('#000000', 0.18))
            self._ph_stroke = Line(rounded_rectangle=(self.x + dp(2), self.y + dp(2), self.width - dp(4), self.height - dp(4), self._radius - dp(2)), width=1.0)

            # Ethiopian-inspired icon: gold disc + green play triangle
            self._ph_disc_color = Color(*_rgba(HIGHLIGHT_COLOR, 0.22))
            self._ph_disc = RoundedRectangle(pos=self.pos, size=(dp(46), dp(46)), radius=[dp(23)])

            self._ph_icon_color = Color(*_rgba(ACCENT_COLOR, 0.95))
            self._ph_play = Triangle(points=[0, 0, 0, 0, 0, 0])

            # Caption bar (no text, just a modern hint line)
            self._ph_hint_color = Color(*_rgba('#FFFFFF', 0.10))
            self._ph_hint = RoundedRectangle(pos=self.pos, size=(dp(84), dp(6)), radius=[dp(3)])

        self._update_placeholder_visibility()

    def _update_canvas(self, *args):
        r = self._radius
        self._shadow.pos = (self.x, self.y - dp(2))
        self._shadow.size = self.size
        self._card.pos = self.pos
        self._card.size = self.size
        self._border.rounded_rectangle = (self.x, self.y, self.width, self.height, r)

        # Placeholder geometry
        self._ph_bg.pos = self.pos
        self._ph_bg.size = self.size
        self._ph_stroke.rounded_rectangle = (
            self.x + dp(2),
            self.y + dp(2),
            max(0, self.width - dp(4)),
            max(0, self.height - dp(4)),
            max(0, r - dp(2)),
        )

        cx, cy = (self.center_x, self.center_y)
        disc = dp(46)
        self._ph_disc.pos = (cx - disc / 2, cy - disc / 2)
        self._ph_disc.size = (disc, disc)

        # Play icon centered in the disc
        tri_w = dp(16)
        tri_h = dp(18)
        self._ph_play.points = [
            cx - tri_w / 2 + dp(2), cy - tri_h / 2,
            cx - tri_w / 2 + dp(2), cy + tri_h / 2,
            cx + tri_w / 2 + dp(2), cy,
        ]

        # Hint bar near bottom
        hint_w = min(self.width * 0.55, dp(92))
        self._ph_hint.size = (hint_w, dp(6))
        self._ph_hint.pos = (cx - hint_w / 2, self.y + dp(10))

    def _update_placeholder_visibility(self, *args):
        # Show placeholder when no real image is available.
        has_image = bool(self.texture) and (self.texture.size[0] > 1 and self.texture.size[1] > 1)
        a = 0.0 if has_image else 1.0

        # Fade placeholder by adjusting alphas (cheap + reliable)
        self._ph_bg_color.rgba = _rgba(BG_TERTIARY, 1.0 * a)
        self._ph_stroke_color.rgba = _rgba('#000000', 0.18 * a)
        self._ph_disc_color.rgba = _rgba(HIGHLIGHT_COLOR, 0.22 * a)
        self._ph_icon_color.rgba = _rgba(ACCENT_COLOR, 0.95 * a)
        self._ph_hint_color.rgba = _rgba('#FFFFFF', 0.10 * a)


class QualityRadioButton(BoxLayout):
    """Visually appealing radio button for quality selection"""
    def __init__(self, quality_text="", size_text="", stream=None, group=None, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'horizontal'
        self.size_hint_y = None
        self.height = dp(44)
        self.spacing = dp(10)
        self.padding = [dp(12), dp(8)]
        self.stream = stream
        self.quality = quality_text
        self.group = group
        self.selected = False
        self._radius = dp(12)
        
        # Radio circle
        self.radio_circle = BoxLayout(
            size_hint=(None, None),
            size=(dp(18), dp(18)),  # Slightly smaller
            padding=dp(1)
        )
        
        # Radio circle background
        with self.radio_circle.canvas.before:
            self.radio_bg_color = Color(0.4, 0.4, 0.4, 1)  # Lighter gray for better visibility
            self.radio_bg = RoundedRectangle(
                pos=self.radio_circle.pos,
                size=self.radio_circle.size,
                radius=[dp(9)]
            )
        
        # Radio circle indicator (inner circle)
        with self.radio_circle.canvas.after:
            self.radio_indicator_color = Color(0.25, 0.25, 0.25, 1)  # Darker for unselected indicator
            self.radio_indicator = RoundedRectangle(
                pos=(self.radio_circle.pos[0] + dp(4), self.radio_circle.pos[1] + dp(4)),
                size=(dp(10), dp(10)),
                radius=[dp(5)]
            )
        
        self.radio_circle.bind(pos=self.update_radio_pos, size=self.update_radio_size)
        self.add_widget(self.radio_circle)
        
        # Content container
        content_layout = BoxLayout(
            orientation='vertical',
            spacing=dp(1)  # Reduced spacing
        )
        
        # Quality label
        self.quality_label = UnicodeLabel(
            text=quality_text,
            font_size=sp(13),  # Slightly smaller
            color=[0.9, 0.9, 0.9, 1],  # Lighter text
            halign='left',
            bold=False
        )
        content_layout.add_widget(self.quality_label)
        
        # Size label
        self.size_label = UnicodeLabel(
            text=size_text,
            font_size=sp(11),  # Smaller font
            color=[0.7, 0.7, 0.7, 1],
            halign='left'
        )
        content_layout.add_widget(self.size_label)
        
        self.add_widget(content_layout)
        
        # Main background
        with self.canvas.before:
            # Shadow
            self.shadow_color = Color(*_rgba('#000000', 0.18))
            self.shadow_rect = RoundedRectangle(
                pos=(self.x, self.y - dp(2)),
                size=self.size,
                radius=[self._radius]
            )
            # Card surface
            self.bg_color = Color(*_rgba(BG_SECONDARY, 1.0))
            self.bg_rect = RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[self._radius]
            )
            # Border
            self.border_color = Color(*_rgba(BORDER_COLOR, 1.0))
            self.border_line = Line(rounded_rectangle=(self.x, self.y, self.width, self.height, self._radius), width=1.0)
            # Left accent strip (hidden unless selected)
            self.accent_color = Color(*_rgba(ACCENT_COLOR, 0.0))
            self.accent_strip = RoundedRectangle(
                pos=(self.x + dp(2), self.y + dp(2)),
                size=(dp(4), max(0, self.height - dp(4))),
                radius=[dp(3)]
            )
        
        self.bind(pos=self.update_bg_pos, size=self.update_bg_size)
    
    def update_radio_pos(self, *args):
        self.radio_bg.pos = self.radio_circle.pos
        self.radio_indicator.pos = (self.radio_circle.pos[0] + dp(4), self.radio_circle.pos[1] + dp(4))
    
    def update_radio_size(self, *args):
        self.radio_bg.size = self.radio_circle.size
        self.radio_indicator.size = (dp(10), dp(10))
    
    def update_bg_pos(self, *args):
        self.shadow_rect.pos = (self.x, self.y - dp(2))
        self.bg_rect.pos = self.pos
        self.border_line.rounded_rectangle = (self.x, self.y, self.width, self.height, self._radius)
        self.accent_strip.pos = (self.x + dp(2), self.y + dp(2))
    
    def update_bg_size(self, *args):
        self.shadow_rect.size = self.size
        self.bg_rect.size = self.size
        self.border_line.rounded_rectangle = (self.x, self.y, self.width, self.height, self._radius)
        self.accent_strip.size = (dp(4), max(0, self.height - dp(4)))
    
    def select(self):
        """Select this radio button"""
        self.selected = True
        # Update radio circle colors for selected state
        self.radio_bg_color.rgba = _rgba(HIGHLIGHT_COLOR, 1.0)
        self.radio_indicator_color.rgba = _rgba('#0B1220', 1.0)   # dark center for contrast
        
        # Update background and text for selected state
        self.bg_color.rgba = _rgba('#13213A', 1.0)
        self.border_color.rgba = _rgba(HIGHLIGHT_COLOR, 0.8)
        self.accent_color.rgba = _rgba(ACCENT_COLOR, 0.95)
        self.quality_label.color = _rgba('#FFFFFF', 1.0)
        self.size_label.color = _rgba(TEXT_PRIMARY, 0.9)
        self.quality_label.bold = True
    
    def deselect(self):
        """Deselect this radio button"""
        self.selected = False
        # Update radio circle colors for unselected state
        self.radio_bg_color.rgba = _rgba(BORDER_COLOR, 1.0)
        self.radio_indicator_color.rgba = _rgba(BG_TERTIARY, 1.0)
        
        # Update background and text for unselected state
        self.bg_color.rgba = _rgba(BG_SECONDARY, 1.0)
        self.border_color.rgba = _rgba(BORDER_COLOR, 1.0)
        self.accent_color.rgba = _rgba(ACCENT_COLOR, 0.0)
        self.quality_label.color = _rgba(TEXT_PRIMARY, 0.95)
        self.size_label.color = _rgba(TEXT_SECONDARY, 1.0)
        self.quality_label.bold = False
    
    def on_touch_down(self, touch):
        if self.collide_point(*touch.pos):
            # Visual feedback on press
            if not self.selected:
                self.bg_color.rgba = _rgba('#18233A', 1.0)
            return True
        return super().on_touch_down(touch)
    
    def on_touch_up(self, touch):
        try:
            if self.collide_point(*touch.pos):
                # Restore normal state
                if not self.selected:
                    self.bg_color.rgba = _rgba(BG_SECONDARY, 1.0)
                # Trigger selection through the group
                if self.group:
                    print(f"DEBUG: Triggering group selection for {self.quality}")
                    self.group.select_option(self)
                return True
            return super().on_touch_up(touch)
        except Exception as e:
            print(f"ERROR in QualityRadioButton.on_touch_up: {str(e)}")
            import traceback
            traceback.print_exc()
            return False


class RadioButtonGroup:
    """Manages a group of radio buttons"""
    def __init__(self):
        self.buttons = []
        self.selected_button = None
        self.app_instance = None  # Reference to the main app
    
    def set_app_instance(self, app):
        """Set the main application instance for callback access"""
        self.app_instance = app
    
    def add_button(self, button):
        button.group = self
        self.buttons.append(button)
    
    def select_option(self, selected_button):
        """Select a button and deselect others"""
        try:
            print(f"DEBUG: Selecting radio button - {selected_button.quality}")  # Debug output
            
            # Deselect all buttons
            for button in self.buttons:
                if button != selected_button:
                    button.deselect()
            
            # Select the chosen button
            selected_button.select()
            self.selected_button = selected_button
            
            # Update main app's selected quality
            if self.app_instance and hasattr(selected_button, 'option_data'):
                print(f"DEBUG: Calling app on_quality_selected with {selected_button.option_data}")
                # Store option_data temporarily for the method to access
                selected_button.option_data_temp = selected_button.option_data
                self.app_instance.on_quality_selected(selected_button, True)
            else:
                print(f"DEBUG: App instance or option_data missing")
                if not self.app_instance:
                    print("DEBUG: No app instance set")
                if not hasattr(selected_button, 'option_data'):
                    print("DEBUG: Button has no option_data attribute")
            
            print(f"DEBUG: Radio button selection completed")
            
        except Exception as e:
            print(f"ERROR in select_option: {str(e)}")
            import traceback
            traceback.print_exc()


class DownloadPopup(Popup):
    """Popup for download progress"""
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Use a modern "card" look instead of the default Popup chrome.
        self.title = ""
        self.separator_height = 0
        self.size_hint = (0.92, 0.34)
        self.auto_dismiss = False
        self.progress_value = 0
        self.background = ''
        self.background_color = [0, 0, 0, 0]
        
        # Build content
        content = BoxLayout(orientation='vertical', spacing=dp(10), padding=dp(14))
        with content.canvas.before:
            self._card_shadow_c = Color(*_rgba('#000000', 0.35))
            self._card_shadow = RoundedRectangle(pos=(content.x, content.y - dp(3)), size=content.size, radius=[dp(18)])
            self._card_bg_c = Color(*_rgba(BG_SECONDARY, 1.0))
            self._card_bg = RoundedRectangle(pos=content.pos, size=content.size, radius=[dp(18)])
            self._card_border_c = Color(*_rgba(BORDER_COLOR, 1.0))
            self._card_border = Line(rounded_rectangle=(content.x, content.y, content.width, content.height, dp(18)), width=1.2)

        def _sync_card(*_):
            r = dp(18)
            self._card_shadow.pos = (content.x, content.y - dp(3))
            self._card_shadow.size = content.size
            self._card_bg.pos = content.pos
            self._card_bg.size = content.size
            self._card_border.rounded_rectangle = (content.x, content.y, content.width, content.height, r)

        content.bind(pos=_sync_card, size=_sync_card)

        header = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(46), spacing=dp(2))
        title_lbl = UnicodeLabel(
            text="Downloading",
            size_hint_y=None,
            height=dp(22),
            font_size=sp(14),
            bold=True,
            color=_rgba(TEXT_PRIMARY, 1.0),
            halign='left',
            valign='middle',
        )
        title_lbl.bind(size=title_lbl.setter('text_size'))
        self._sub_lbl = UnicodeLabel(
            text="Preparing…",
            size_hint_y=None,
            height=dp(20),
            font_size=sp(11),
            color=_rgba(TEXT_SECONDARY, 1.0),
            halign='left',
            valign='middle',
        )
        self._sub_lbl.bind(size=self._sub_lbl.setter('text_size'))
        header.add_widget(title_lbl)
        header.add_widget(self._sub_lbl)
        content.add_widget(header)
        
        # Progress bar (sleek, rounded)
        self.progress_bar = ProgressBar(max=100, value=0)
        bar_wrap = BoxLayout(size_hint_y=None, height=dp(14))
        with bar_wrap.canvas.before:
            self._track_c = Color(*_rgba(BG_TERTIARY, 1.0))
            self._track = RoundedRectangle(pos=bar_wrap.pos, size=bar_wrap.size, radius=[dp(8)])
            self._fill_c = Color(*_rgba(ACCENT_COLOR, 1.0))
            self._fill = RoundedRectangle(pos=bar_wrap.pos, size=(0, bar_wrap.height), radius=[dp(8)])
            # A subtle top highlight makes it feel more "premium"
            self._hilite_c = Color(*_rgba('#FFFFFF', 0.08))
            self._hilite = RoundedRectangle(pos=(bar_wrap.x, bar_wrap.y + bar_wrap.height - dp(3)), size=(0, dp(2)), radius=[dp(2)])

        def _sync_bar(*_):
            r = dp(8)
            self._track.pos = bar_wrap.pos
            self._track.size = bar_wrap.size
            # Keep the fill rounded when near 0
            self._fill.radius = [r]
            self._hilite.radius = [dp(2)]
            self._update_fill_geometry()

        bar_wrap.bind(pos=_sync_bar, size=_sync_bar)
        bar_wrap.add_widget(self.progress_bar)  # keep for logical value storage
        self.progress_bar.opacity = 0  # hide default visuals
        content.add_widget(bar_wrap)
        
        # Progress label with Unicode support
        self.prog_label = UnicodeLabel(
            text="Initializing...",
            size_hint_y=None,
            height=dp(30),
            font_size=sp(11),
            color=_rgba(TEXT_PRIMARY, 0.98),
            halign='left',
            valign='middle',
        )
        self.prog_label.bind(size=self.prog_label.setter('text_size'))
        content.add_widget(self.prog_label)
        
        # Cancel button
        self.cancel_btn = CustomButton(
            text="Cancel",
            outline=True,
            size_hint_y=None,
            height=dp(36)  # Slightly smaller height
        )
        content.add_widget(self.cancel_btn)
        
        self.content = content

    def _update_fill_geometry(self):
        # Geometry for the custom-drawn progress bar fill.
        try:
            max_v = float(self.progress_bar.max) if self.progress_bar.max else 100.0
            v = float(self.progress_bar.value or 0.0)
            pct = 0.0 if max_v <= 0 else max(0.0, min(1.0, v / max_v))

            # Locate the wrapper (the track/fill is drawn there)
            bar_wrap = self._track  # marker instruction; we read its geometry
            x, y = bar_wrap.pos
            w, h = bar_wrap.size
            fill_w = max(0.0, w * pct)

            self._fill.pos = (x, y)
            self._fill.size = (fill_w, h)

            self._hilite.pos = (x, y + h - dp(3))
            self._hilite.size = (fill_w, dp(2))
        except Exception:
            pass
    
    def update_progress(self, value, text=None):
        self.progress_bar.value = value
        self._update_fill_geometry()
        if text:
            self.prog_label.text = text
            # Mirror a short, calmer status line in the header for polish.
            try:
                self._sub_lbl.text = text
            except Exception:
                pass


class FolderPickerPopup(Popup):
    """Popup for folder selection"""
    def __init__(self, current_path, callback, **kwargs):
        super().__init__(**kwargs)
        self.title = "Select Download Folder"
        self.size_hint = (0.9, 0.8)
        self.callback = callback
        
        content = BoxLayout(orientation='vertical', spacing=dp(10), padding=dp(10))
        
        # File chooser
        self.file_chooser = FileChooserListView(
            path=current_path,
            dirselect=True,
            filters=['!.*', '*/'],
            size_hint_y=0.8
        )
        content.add_widget(self.file_chooser)
        
        # Buttons
        btn_layout = BoxLayout(size_hint_y=None, height=dp(40), spacing=dp(10))
        
        select_btn = CustomButton(text="Select", size_hint_x=0.5, height=dp(36))  # Slightly smaller height
        select_btn.bind(on_release=self.select_folder)
        
        cancel_btn = CustomButton(text="Cancel", outline=True, size_hint_x=0.5, height=dp(36))  # Slightly smaller height
        cancel_btn.bind(on_release=self.dismiss)
        
        btn_layout.add_widget(select_btn)
        btn_layout.add_widget(cancel_btn)
        content.add_widget(btn_layout)
        
        self.content = content
    
    def select_folder(self, instance):
        if self.file_chooser.selection:
            self.callback(self.file_chooser.selection[0])
        self.dismiss()


class YouTubeDownloaderMobile(App):
    """Main Mobile Application Class"""
    
    # Properties for UI binding
    url_text = StringProperty("")
    video_title = StringProperty("")  # Will store raw title with Unicode
    video_title_display = StringProperty("")  # For display with truncation
    playlist_count = StringProperty("")
    status_message = StringProperty("Ready")
    fetch_status = StringProperty("")
    is_playlist_mode = BooleanProperty(False)
    download_enabled = BooleanProperty(False)
    current_folder = StringProperty("")
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.current_yt_object = None
        self.current_video_info = None
        self.download_canceled = False
        self.download_thread = None
        self.download_popup = None
        self.download_type = "video"
        self.quality_options = []
        self.selected_quality = None
        self.selected_stream = None
        self.custom_filename = None
        self.quality_radio_group = RadioButtonGroup()
        # Thumbnail requests can complete out-of-order (background thread).
        # Use a token so only the latest fetch updates the UI.
        self._thumb_request_token = 0

        # Initial fallback; will be replaced by get_download_path()/config.
        self.download_path = os.path.join(os.getcwd(), DEFAULT_DOWNLOAD_FOLDER_NAME)
        self.current_folder = self.download_path
        self.store = None

        try:
            self.download_path = self.get_download_path()
            self.current_folder = self.download_path
        except Exception:
            pass

        try:
            self.store = JsonStore('by_downloader_config.json')
            self.load_config()
        except Exception:
            self.store = None

        # Permissions requested in on_start() when activity is ready
    
    def build(self):
        """Build the application UI - Compact single screen layout"""
        self.title = APP_NAME
        Window.clearcolor = _rgba(BG_PRIMARY, 1.0)
        
        # Root container
        #
        # Using a BoxLayout as the root is more predictable across devices than
        # FloatLayout for "full height" layouts. Some OEMs/reporting setups can
        # yield odd widget sizing inside FloatLayout + ScrollView combinations.
        root = BoxLayout(orientation='vertical')
        
        # Wrap main content in a ScrollView for better mobile compatibility
        scroll_view = ScrollView(
            do_scroll_x=False,
            do_scroll_y=True,
            size_hint=(1, 1),
        )
        
        # Main container
        main_layout = BoxLayout(
            orientation='vertical',
            size_hint_y=None,  # Allow vertical scrolling
            padding=[dp(14), dp(12)],
            spacing=dp(10)
        )
        main_layout.bind(minimum_height=main_layout.setter('height'))
        
        # Title
        title_label = UnicodeLabel(
            text=APP_NAME,
            font_size=sp(18),
            size_hint_y=None,
            height=dp(45),
            halign='center',
            color=_rgba(ACCENT_COLOR),
            bold=True,
            valign='middle'
        )
        title_label.bind(size=title_label.setter('text_size'))
        main_layout.add_widget(title_label)
        
        # URL Input Section (Compact)
        url_layout = BoxLayout(
            size_hint_y=None,
            height=dp(45),
            spacing=dp(5)
        )
        
        self.url_input = CustomTextInput(
            hint_text="YouTube URL",
            multiline=False,
            text=self.url_text,
            height=dp(40)
        )
        self.url_input.bind(text=self.on_url_text_change)
        url_layout.add_widget(self.url_input)
        
        paste_btn = CustomButton(
            text="Paste",
            size_hint_x=0.25,
            outline=True,
            height=dp(32),
            font_size=sp(11)
        )
        paste_btn.bind(on_release=self.paste_url)
        url_layout.add_widget(paste_btn)
        
        main_layout.add_widget(url_layout)
        
        # Folder Selection Row
        folder_layout = BoxLayout(
            size_hint_y=None,
            height=dp(35),
            spacing=dp(5)
        )
        
        _folder_text = (self.current_folder or self.download_path or DEFAULT_DOWNLOAD_FOLDER_NAME) or ""
        if not isinstance(_folder_text, str):
            _folder_text = str(_folder_text)
        folder_display = UnicodeLabel(
            text=_folder_text[:40] + "..." if len(_folder_text) > 40 else _folder_text,
            size_hint_x=0.7,
            font_size=sp(10),
            color=[0.8, 0.8, 0.8, 1],
            halign='left'
        )
        self.folder_display = folder_display
        folder_layout.add_widget(folder_display)
        
        folder_btn = CustomButton(
            text="Browse",
            size_hint_x=0.3,
            outline=True,
            height=dp(32),
            font_size=sp(10)
        )
        folder_btn.bind(on_release=self.open_folder_picker)
        folder_layout.add_widget(folder_btn)
        
        main_layout.add_widget(folder_layout)
        
        # Info Section - Thumbnail and Title with Rename
        info_layout = BoxLayout(
            size_hint_y=None,
            height=dp(110),  # Reduced height for better space usage
            spacing=dp(8)
        )
        
        # Thumbnail
        self.thumbnail = ThumbnailImage()
        info_layout.add_widget(self.thumbnail)
        
        # Title and Rename
        title_box = BoxLayout(
            orientation='vertical',
            spacing=dp(2),
            size_hint_x=0.7  # Take up 70% of the available space
        )
        
        # Title display (always visible)
        self.title_display = UnicodeLabel(
            text=self.video_title_display,
            font_size=sp(11),
            color=[0.9, 0.9, 0.9, 1],
            halign='left',
            valign='top',
            text_size=(dp(180), None),  # Set fixed width for proper line wrapping
            size_hint_y=None,  # Allow height to adjust based on content
            markup=False  # Avoid markup parsing issues with brackets in video titles
        )
        # Bind size to text_size to allow proper text wrapping
        self.title_display.bind(size=self.title_display.setter('text_size'))
        title_box.add_widget(self.title_display)
        
        # Rename button
        rename_btn = CustomButton(
            text="Rename",
            size_hint_y=None,
            height=dp(32),
            outline=True,
            font_size=sp(10)
        )
        rename_btn.bind(on_release=self.show_rename_popup)
        title_box.add_widget(rename_btn)
        
        # Bind the title_box height to its children's total height
        title_box.bind(minimum_height=title_box.setter('height'))
        
        info_layout.add_widget(title_box)
        main_layout.add_widget(info_layout)
        
        # Fetch Status
        self.fetch_status_label = UnicodeLabel(
            text=self.fetch_status,
            size_hint_y=None,
            height=dp(20),
            font_size=sp(11),
            color=[0.8, 0.8, 0.8, 1]
        )
        main_layout.add_widget(self.fetch_status_label)
        
        # Download Type Toggle
        type_layout = BoxLayout(
            size_hint_y=None,
            height=dp(30),
            spacing=dp(5)
        )
        
        self.video_toggle = CustomToggleButton(
            text="Video",
            group="download_type",
            state='down',
            size_hint_x=0.5,
            height=dp(40)
        )
        self.video_toggle.bind(on_release=lambda x: self.set_download_type("video"))
        type_layout.add_widget(self.video_toggle)
        
        self.audio_toggle = CustomToggleButton(
            text="Audio",
            group="download_type",
            size_hint_x=0.5,
            height=dp(40)
        )
        self.audio_toggle.bind(on_release=lambda x: self.set_download_type("audio"))
        type_layout.add_widget(self.audio_toggle)
        
        main_layout.add_widget(type_layout)
        
        # Quality Selection with Size Display
        quality_label = UnicodeLabel(
            text="Quality",
            size_hint_y=None,
            height=dp(20),
            halign='left',
            color=_rgba(TEXT_SECONDARY, 1.0),
            font_size=sp(11),
            bold=True
        )
        main_layout.add_widget(quality_label)
        
        # Quality options container (scrollable if many options)
        quality_scroll = ScrollView(
            size_hint_y=None,
            height=dp(100),  # Reduced from 120 to 100
            do_scroll_x=False,
            do_scroll_y=True
        )
        
        self.quality_container = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            spacing=dp(6)
        )
        self.quality_container.bind(minimum_height=self.quality_container.setter('height'))
        
        quality_scroll.add_widget(self.quality_container)
        main_layout.add_widget(quality_scroll)
        
        # Playlist Range Controls (hidden by default)
        self.playlist_controls = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            height=dp(0),  # Hidden by default (avoid awkward empty space)
            opacity=0,
            disabled=True,
            spacing=dp(4)  # Reduced spacing
        )
        
        # Download Range Options
        range_options_layout = BoxLayout(
            size_hint_y=None,
            height=dp(25),
            spacing=dp(5)
        )
        
        self.all_videos_toggle = CustomToggleButton(
            text="All Videos",
            group="range_type",
            state='down',
            size_hint_x=0.5,
            font_size=sp(11),
            height=dp(36)
        )
        self.all_videos_toggle.bind(on_release=lambda x: self.set_range_type("all"))
        range_options_layout.add_widget(self.all_videos_toggle)
        
        self.custom_range_toggle = CustomToggleButton(
            text="Custom Range",
            group="range_type",
            state='normal',
            size_hint_x=0.5,
            font_size=sp(11),
            height=dp(36)
        )
        self.custom_range_toggle.bind(on_release=lambda x: self.set_range_type("custom"))
        range_options_layout.add_widget(self.custom_range_toggle)
        
        self.playlist_controls.add_widget(range_options_layout)
        
        # Custom Range Inputs
        self.range_inputs_layout = BoxLayout(
            size_hint_y=None,
            height=dp(28),
            spacing=dp(5),
            opacity=0,  # Hidden by default
            disabled=True
        )
        self.range_inputs_layout.add_widget(UnicodeLabel(
            text="From:",
            size_hint_x=0.15,
            color=[0.8, 0.8, 0.8, 1],
            font_size=sp(10)
        ))
        
        self.start_input = CustomTextInput(
            text="1",
            multiline=False,
            size_hint_x=0.20,  # Reduced width
            height=dp(28),
            input_filter='int',
            font_size=sp(10)
        )
        self.range_inputs_layout.add_widget(self.start_input)
        
        self.range_inputs_layout.add_widget(UnicodeLabel(
            text="to",
            size_hint_x=0.1,
            color=[0.8, 0.8, 0.8, 1],
            font_size=sp(10)
        ))
        
        self.end_input = CustomTextInput(
            text="",
            multiline=False,
            size_hint_x=0.20,  # Reduced width
            height=dp(28),
            input_filter='int',
            font_size=sp(10)
        )
        self.range_inputs_layout.add_widget(self.end_input)
        
        self.playlist_controls.add_widget(self.range_inputs_layout)
        
        # Video count display
        self.video_count_label = UnicodeLabel(
            text="",
            size_hint_y=None,
            height=dp(20),
            color=[0.8, 0.8, 0.8, 1],
            font_size=sp(10),
            halign='left'
        )
        self.playlist_controls.add_widget(self.video_count_label)
        
        main_layout.add_widget(self.playlist_controls)
        
        # Download and Clear buttons
        button_layout = BoxLayout(
            size_hint_y=None,
            height=dp(90),  # Reduced height for better space usage
            spacing=dp(8),  # Reduced spacing
            orientation='vertical'
        )
        
        self.download_btn = CustomButton(
            text="Start Download",
            size_hint_y=None,
            height=dp(36)  # Slightly smaller height
        )
        self.download_btn.bind(on_release=self.start_download)
        button_layout.add_widget(self.download_btn)
        
        clear_btn = CustomButton(
            text="Clear",
            size_hint_y=None,
            height=dp(36),  # Slightly smaller height
            outline=True
        )
        clear_btn.bind(on_release=self.clear_all)
        button_layout.add_widget(clear_btn)
        
        main_layout.add_widget(button_layout)
        
        # Status bar
        status_bar = UnicodeLabel(
            text=self.status_message,
            size_hint_y=None,
            height=dp(20),
            color=[0.7, 0.7, 0.7, 1],
            font_size=sp(10)
        )
        main_layout.add_widget(status_bar)
        
        # Add the scrollable content to the scroll view and then to root
        scroll_view.add_widget(main_layout)
        root.add_widget(scroll_view)
        
        return root
    
    def get_download_path(self):
        """
        Get default download path.
        
        - Android: external shared storage under the public Downloads folder,
          e.g. `/storage/emulated/0/Download/BY Download`, so files are
          visible to file managers while respecting scoped storage rules.
        - Other platforms: user home + `DEFAULT_DOWNLOAD_FOLDER_NAME`.
        """
        if platform == 'android':
            try:
                # Use the OS-reported primary external storage root and place
                # our folder under the public Downloads directory to avoid
                # permission issues on newer Android versions.
                from android.storage import primary_external_storage_path
                base_path = primary_external_storage_path()
            except Exception:
                base_path = "/storage/emulated/0"
            download_root = os.path.join(base_path, "Download")
            return os.path.join(download_root, DEFAULT_DOWNLOAD_FOLDER_NAME)
        
        # iOS and desktop: fall back to a folder in the user's documents/home.
        base_path = None
        if platform == 'ios':
            try:
                from plyer import storagepath
                base_path = storagepath.get_documents_dir()
            except Exception:
                base_path = os.path.expanduser("~")
        else:
            base_path = os.path.expanduser("~")
        if not base_path:
            base_path = os.getcwd()
        return os.path.join(str(base_path), DEFAULT_DOWNLOAD_FOLDER_NAME)
    
    def request_android_permissions(self):
        """Request necessary permissions on Android"""
        try:
            from android.permissions import request_permissions, Permission
            request_permissions([
                Permission.INTERNET,
                Permission.ACCESS_NETWORK_STATE,
                Permission.ACCESS_WIFI_STATE,
                Permission.WRITE_EXTERNAL_STORAGE,
                Permission.READ_EXTERNAL_STORAGE,
            ])
        except Exception:
            pass
    
    def load_config(self):
        """Load configuration from storage. Never raises."""
        try:
            if self.store and self.store.exists('download_path'):
                data = self.store.get('download_path')
                path = data.get('path') if isinstance(data, dict) else None
                if path and isinstance(path, str) and path.strip():
                    self.download_path = path.strip()
                    self.current_folder = self.download_path
        except Exception:
            pass
        try:
            self.ensure_download_dir()
        except Exception:
            pass

    def ensure_download_dir(self):
        """Ensure download directory exists. Never raises."""
        try:
            if self.download_path:
                os.makedirs(self.download_path, exist_ok=True)
        except Exception:
            pass
    
    def save_config(self):
        """Save configuration to storage. Never raises."""
        try:
            if self.store and self.download_path:
                self.store.put('download_path', path=self.download_path)
        except Exception:
            pass
    
    def open_folder_picker(self, instance):
        """Open folder picker: SAF on Android, FileChooser on desktop."""
        if platform == 'android':
            self._open_android_saf_picker()
        else:
            FolderPickerPopup(self.download_path, self.set_download_folder).open()

    def _open_android_saf_picker(self):
        """Launch Android Storage Access Framework folder picker."""
        try:
            from android import activity
            from jnius import autoclass

            Intent = autoclass('android.content.Intent')
            PythonActivity = autoclass('org.kivy.android.PythonActivity')
            mActivity = PythonActivity.mActivity
            DocumentsContract = autoclass('android.provider.DocumentsContract')
            Activity = autoclass('android.app.Activity')

            REQUEST_OPEN_TREE = 1001

            def on_activity_result(request_code, result_code, intent):
                if request_code != REQUEST_OPEN_TREE:
                    return
                if result_code != Activity.RESULT_OK or intent is None:
                    return
                uri = intent.getData()
                if uri is None:
                    return
                try:
                    doc_id = DocumentsContract.getTreeDocumentId(uri)
                    if doc_id and doc_id.startswith('primary:'):
                        path_part = doc_id.replace('primary:', '', 1)
                        base = '/storage/emulated/0'
                        path = os.path.join(base, path_part) if path_part else base
                        content_resolver = mActivity.getContentResolver()
                        flags = Intent.FLAG_GRANT_READ_URI_PERMISSION | Intent.FLAG_GRANT_WRITE_URI_PERMISSION
                        content_resolver.takePersistableUriPermission(uri, flags)
                        Clock.schedule_once(lambda dt: self.set_download_folder(path))
                except Exception as e:
                    Clock.schedule_once(lambda dt: self.show_error("Folder Error", str(e)))

            activity.bind(on_activity_result=on_activity_result)
            intent = Intent(Intent.ACTION_OPEN_DOCUMENT_TREE)
            mActivity.startActivityForResult(intent, REQUEST_OPEN_TREE)
        except Exception as e:
            self.show_error("Browse Error", f"Could not open folder picker: {e}")
    
    def set_download_folder(self, folder_path):
        """Set new download folder"""
        if not folder_path or not isinstance(folder_path, str):
            return
        self.download_path = folder_path
        self.current_folder = folder_path
        if hasattr(self, 'folder_display') and self.folder_display:
            self.folder_display.text = folder_path[:30] + "..." if len(folder_path) > 30 else folder_path
        self.ensure_download_dir()
        self.save_config()
    
    def on_url_text_change(self, instance, value):
        """Handle URL text changes"""
        self.url_text = value
        # Some platforms/themes can reset TextInput colors after paste.
        # Re-assert high-contrast colors so pasted URLs remain readable.
        try:
            instance.foreground_color = _rgba('#FFFFFF', 1.0)
            instance.hint_text_color = _rgba('#FFFFFF', 0.70)
            instance.cursor_color = _rgba(ACCENT_COLOR, 1.0)
            instance.selection_color = _rgba(ACCENT_COLOR, 0.35)
            instance.selection_text_color = _rgba('#FFFFFF', 1.0)
        except Exception:
            pass
        Clock.unschedule(self.schedule_fetch)
        Clock.schedule_once(self.schedule_fetch, 1.5)
    
    def schedule_fetch(self, dt):
        """Schedule info fetch"""
        self.fetch_info()
    
    def paste_url(self, instance):
        """Paste URL from clipboard"""
        try:
            clipboard_text = Clipboard.paste()
            if clipboard_text:
                self.url_input.text = clipboard_text
                Clock.schedule_once(lambda dt: self.fetch_info(), 0.1)
        except Exception as e:
            self.show_error("Paste Error", str(e))
    
    def show_rename_popup(self, instance):
        """Show popup to rename file"""
        if not self.current_video_info:
            self.show_error("Error", "No video loaded")
            return
        
        content = BoxLayout(orientation='vertical', spacing=dp(10), padding=dp(10))
        
        text_input = CustomTextInput(
            text=self.get_safe_filename(self.current_video_info.get('title', 'video')),
            multiline=False,
            height=dp(40)
        )
        content.add_widget(text_input)
        
        btn_layout = BoxLayout(size_hint_y=None, height=dp(40), spacing=dp(10))
        
        def rename(instance):
            new_name = text_input.text.strip()
            if new_name:
                self.custom_filename = new_name
                self.status_message = f"Filename set to: {new_name}"
            popup.dismiss()
        
        save_btn = CustomButton(text="Save", size_hint_x=0.5, height=dp(36))  # Slightly smaller height
        save_btn.bind(on_release=rename)
        
        cancel_btn = CustomButton(text="Cancel", outline=True, size_hint_x=0.5, height=dp(36))  # Slightly smaller height
        
        btn_layout.add_widget(save_btn)
        btn_layout.add_widget(cancel_btn)
        content.add_widget(btn_layout)
        
        popup = Popup(
            title="Rename File",
            content=content,
            size_hint=(0.8, 0.3)
        )
        cancel_btn.bind(on_release=popup.dismiss)
        popup.open()
    
    def fetch_info(self):
        """Fetch video/playlist information"""
        url = self.url_text.strip()
        
        if not url:
            self.clear_info()
            return
        
        # Check if valid YouTube URL
        is_valid, is_playlist = self.is_valid_youtube_url(url)
        if not is_valid:
            # On Android many URLs come from the YouTube app with unusual formats
            # If it still looks like a YouTube URL, try anyway and let pytubefix decide.
            if 'youtu' not in url:
                self.fetch_status = "Invalid YouTube URL"
                return
            print(f"DEBUG: Forcing fetch on non-standard YouTube URL: {url}")
        
        self.fetch_status = "Fetching info..."
        self.is_playlist_mode = is_playlist
        
        # Update UI for playlist mode
        if is_playlist:
            self.playlist_controls.opacity = 1
            self.playlist_controls.disabled = False
            self.playlist_controls.height = dp(90)
        else:
            self.playlist_controls.opacity = 0
            self.playlist_controls.disabled = True
            self.playlist_controls.height = dp(0)

        # Launch background thread to actually fetch info so the UI
        # remains responsive on mobile.
        try:
            threading.Thread(
                target=self.fetch_info_thread,
                args=(url,),
                daemon=True
            ).start()
        except Exception as e:
            # Fallback: report error to user if thread creation fails.
            err_msg = f"Unable to start fetch: {e}"
            self.fetch_info_error(err_msg)
        
    def fetch_info_thread(self, url):
        """Thread for fetching video/playlist info"""
        try:
            if YouTube is None or Playlist is None:
                msg = "pytubefix library not available"
                print(f"FETCH_ERROR: {msg}")
                Clock.schedule_once(lambda dt: self.fetch_info_error(msg))
                return
            
            # Normalize URL to HTTPS to avoid mixed-content / cleartext issues.
            normalized_url = self._ensure_https(url)
            
            if self.is_playlist_mode:
                # Let pytubefix manage client/PoToken/bypass strategy internally.
                yt_obj = Playlist(normalized_url)
                # Avoid forcing full materialization of the playlist here; store
                # only the basic metadata we need for the UI.
                try:
                    video_count = len(list(yt_obj.video_urls))
                except Exception:
                    video_count = 0
                # Prepare base info dict; thumbnail will be filled once we
                # successfully resolve the first video.
                info = {
                    'title': yt_obj.title,
                    'thumbnail': None,
                    'video_count': video_count
                }
                self.current_yt_object = yt_obj
                self.current_video_info = info
                
                # For playlists, attempt to derive quality options and thumbnail
                # from the first video; if anything fails, fall back to default
                # estimated options but keep the rest of the UI working.
                try:
                    # Resolve the first video URL and build a YouTube object from it.
                    first_video_url = yt_obj.video_urls[0]
                    print(f"DEBUG: Using first video {first_video_url} for quality options and thumbnail")
                    first_video = YouTube(first_video_url)
                    # Set playlist thumbnail from the first video's thumbnail.
                    try:
                        thumb_url = getattr(first_video, "thumbnail_url", None)
                        if thumb_url:
                            info["thumbnail"] = self._ensure_https(thumb_url)
                    except Exception as thumb_err:
                        print(f"DEBUG: Could not get playlist thumbnail from first video: {thumb_err}")
                    # Calculate quality options from the first video.
                    self.calculate_accurate_sizes(first_video)
                except Exception as e:
                    print(f"DEBUG: Could not get first video, using default quality options: {e}")
                    self.create_default_quality_options()
                
                Clock.schedule_once(lambda dt: self.update_info_gui(info))
            else:
                # Standard YouTube object; rely on pytubefix defaults for client
                # selection and bot-detection mitigation.
                yt_obj = YouTube(normalized_url)

                # Access title; any failures are handled by the outer try/except
                # and reported via fetch_info_error.
                title = yt_obj.title
                
                info = {
                    'title': title,
                    'thumbnail': self._ensure_https(yt_obj.thumbnail_url),
                    'description': yt_obj.description,
                    'views': yt_obj.views,
                    'length': yt_obj.length,
                    'rating': yt_obj.rating,
                    'video_count': 1
                }
                
                self.current_yt_object = yt_obj
                self.current_video_info = info
                
                # Calculate accurate sizes for all qualities
                self.calculate_accurate_sizes(yt_obj)
                
                Clock.schedule_once(lambda dt: self.update_info_gui(info))
            
        except Exception as error:
            # Log full traceback so it is visible in logcat
            print(f"FETCH_ERROR in fetch_info_thread: {repr(error)}")
            print(f"FETCH_ERROR_LOG: {str(error)}")
            traceback.print_exc()
            err_msg = str(error)
            Clock.schedule_once(lambda dt, msg=err_msg: self.fetch_info_error(msg))
        
        # Default video qualities with estimated sizes
        video_qualities = [
            ('1080p', '1080p', 150 * 1024 * 1024),  # 150 MB estimate
            ('720p', '720p', 80 * 1024 * 1024),     # 80 MB estimate
            ('480p', '480p', 40 * 1024 * 1024),     # 40 MB estimate
            ('360p', '360p', 25 * 1024 * 1024),     # 25 MB estimate
            ('240p', '240p', 15 * 1024 * 1024)      # 15 MB estimate
        ]
        
        # Default audio qualities with estimated sizes
        audio_qualities = [
            ('256kbps', '256kbps', 10 * 1024 * 1024),  # 10 MB estimate
            ('128kbps', '128kbps', 5 * 1024 * 1024),    # 5 MB estimate
            ('48kbps', '48kbps', 2 * 1024 * 1024)       # 2 MB estimate
        ]
        
        # Add video options
        for display, value, size in video_qualities:
            self.quality_options.append({
                'display': display,
                'value': value,
                'size': size,
                'size_str': self.format_bytes(size),
                'stream': None,
                'type': 'video',
                'estimated': True
            })
        
        # Add audio options
        for display, value, size in audio_qualities:
            self.quality_options.append({
                'display': display,
                'value': value,
                'size': size,
                'size_str': self.format_bytes(size),
                'stream': None,
                'type': 'audio',
                'estimated': True
            })

    def calculate_accurate_sizes(self, yt_object):
        """Calculate accurate file sizes for all quality options"""
        self.quality_options = []
        
        # Define quality mappings with exact resolution/bitrate strings
        video_qualities = {
            '1080p': '1080p',
            '720p': '720p',
            '480p': '480p',
            '360p': '360p',
            '240p': '240p'
        }
        
        audio_qualities = {
            '256kbps': '256kbps',
            '128kbps': '128kbps',
            '48kbps': '48kbps'
        }
        
        # Get all progressive streams (video+audio)
        try:
            progressive_streams = list(yt_object.streams.filter(progressive=True))
        except Exception as e:
            print(f"DEBUG: RegexMatchError in progressive streams: {e}")
            progressive_streams = []
        
        # Process video qualities
        for quality_display, quality_value in video_qualities.items():
            # Try to find exact match
            stream = None
            for s in progressive_streams:
                if s.resolution == quality_value:
                    stream = s
                    break
            
            if stream and stream.filesize:
                size = stream.filesize
                size_str = self.format_bytes(size)
                self.quality_options.append({
                    'display': quality_display,
                    'value': quality_value,
                    'size': size,
                    'size_str': size_str,
                    'stream': stream,
                    'type': 'video'
                })
            else:
                # If exact match not found, estimate based on similar resolution
                estimated_size = self.estimate_video_size(quality_value, progressive_streams)
                size_str = self.format_bytes(estimated_size) if estimated_size else "N/A"
                self.quality_options.append({
                    'display': quality_display,
                    'value': quality_value,
                    'size': estimated_size,
                    'size_str': size_str,
                    'stream': None,
                    'type': 'video',
                    'estimated': True
                })
        
        # Get audio streams
        try:
            audio_streams = list(yt_object.streams.filter(only_audio=True))
        except Exception as e:
            print(f"DEBUG: RegexMatchError in audio streams: {e}")
            audio_streams = []
        
        # Process audio qualities
        for quality_display, quality_value in audio_qualities.items():
            # Try to find exact match
            stream = None
            for s in audio_streams:
                if s.abr == quality_value:
                    stream = s
                    break
            
            if stream and stream.filesize:
                size = stream.filesize
                size_str = self.format_bytes(size)
                self.quality_options.append({
                    'display': quality_display,
                    'value': quality_value,
                    'size': size,
                    'size_str': size_str,
                    'stream': stream,
                    'type': 'audio'
                })
            else:
                # If exact match not found, use average audio size
                estimated_size = self.estimate_audio_size(quality_value, audio_streams)
                size_str = self.format_bytes(estimated_size) if estimated_size else "N/A"
                self.quality_options.append({
                    'display': quality_display,
                    'value': quality_value,
                    'size': estimated_size,
                    'size_str': size_str,
                    'stream': None,
                    'type': 'audio',
                    'estimated': True
                })

    def create_default_quality_options(self):
        """Fallback quality options used when accurate sizes can't be calculated."""
        self.quality_options = []
        
        # Default video qualities with estimated sizes
        video_qualities = [
            ('1080p', '1080p', 150 * 1024 * 1024),  # 150 MB estimate
            ('720p', '720p', 80 * 1024 * 1024),     # 80 MB estimate
            ('480p', '480p', 40 * 1024 * 1024),     # 40 MB estimate
            ('360p', '360p', 25 * 1024 * 1024),     # 25 MB estimate
            ('240p', '240p', 15 * 1024 * 1024)      # 15 MB estimate
        ]
        
        # Default audio qualities with estimated sizes
        audio_qualities = [
            ('256kbps', '256kbps', 10 * 1024 * 1024),  # 10 MB estimate
            ('128kbps', '128kbps', 5 * 1024 * 1024),   # 5 MB estimate
            ('48kbps', '48kbps', 2 * 1024 * 1024)      # 2 MB estimate
        ]
        
        # Add video options
        for display, value, size in video_qualities:
            self.quality_options.append({
                'display': display,
                'value': value,
                'size': size,
                'size_str': self.format_bytes(size),
                'stream': None,
                'type': 'video',
                'estimated': True
            })
        
        # Add audio options
        for display, value, size in audio_qualities:
            self.quality_options.append({
                'display': display,
                'value': value,
                'size': size,
                'size_str': self.format_bytes(size),
                'stream': None,
                'type': 'audio',
                'estimated': True
            })

    def estimate_video_size(self, target_resolution, streams):
        """Estimate video size based on similar streams"""
        if not streams:
            # Default estimates based on typical 5-minute video
            estimates = {
                '1080p': 150 * 1024 * 1024,  # 150 MB
                '720p': 80 * 1024 * 1024,     # 80 MB
                '480p': 40 * 1024 * 1024,     # 40 MB
                '360p': 25 * 1024 * 1024,     # 25 MB
                '240p': 15 * 1024 * 1024      # 15 MB
            }
            return estimates.get(target_resolution, 50 * 1024 * 1024)
        
        # Try to estimate based on available streams
        sizes = [s.filesize for s in streams if s.filesize]
        if sizes:
            avg_size = sum(sizes) / len(sizes)
            # Adjust based on resolution
            if target_resolution == '1080p':
                return avg_size * 1.5
            elif target_resolution == '720p':
                return avg_size
            elif target_resolution == '480p':
                return avg_size * 0.6
            elif target_resolution == '360p':
                return avg_size * 0.4
            elif target_resolution == '240p':
                return avg_size * 0.25
        
        return None
    
    def estimate_audio_size(self, target_bitrate, streams):
        """Estimate audio size based on similar streams"""
        if not streams:
            # Default estimates based on typical 5-minute audio
            estimates = {
                '256kbps': 10 * 1024 * 1024,  # 10 MB
                '128kbps': 5 * 1024 * 1024,    # 5 MB
                '48kbps': 2 * 1024 * 1024      # 2 MB
            }
            return estimates.get(target_bitrate, 5 * 1024 * 1024)
        
        # Try to estimate based on available streams
        sizes = [s.filesize for s in streams if s.filesize]
        if sizes:
            avg_size = sum(sizes) / len(sizes)
            # Adjust based on bitrate
            if target_bitrate == '256kbps':
                return avg_size * 1.5
            elif target_bitrate == '128kbps':
                return avg_size
            elif target_bitrate == '48kbps':
                return avg_size * 0.4
        
        return None
    
    def update_info_gui(self, info):
        """Update GUI with fetched information"""
        self.current_video_info = info
        
        # Update title display with Unicode support
        self.video_title = info['title'] or 'N/A'
        # Truncate for display if too long
        if len(self.video_title) > 40:
            self.video_title_display = self.video_title[:37] + "..."
        else:
            self.video_title_display = self.video_title
        
        # Update the title label
        if hasattr(self, 'title_display'):
            self.title_display.text = self.video_title_display
        
        # Load thumbnail
        if info.get('thumbnail'):
            self._thumb_request_token += 1
            token = self._thumb_request_token
            threading.Thread(
                target=self.load_thumbnail_thread,
                args=(info['thumbnail'], token),
                daemon=True
            ).start()
        
        # Update quality options based on current type
        self.update_quality_options()
        
        # Update video count display if in playlist mode
        if self.is_playlist_mode and self.current_video_info:
            video_count = self.current_video_info.get('video_count', 0)
            self.video_count_label.text = f"Total videos: {video_count}"
        
        self.download_enabled = True
        self.download_btn.disabled = False
        self.fetch_status = "Info fetched successfully"
        self.status_message = "Ready to download"
    
    def update_quality_options(self):
        """Update quality options with visually appealing radio buttons"""
        self.quality_container.clear_widgets()
        self.quality_radio_group = RadioButtonGroup()  # Reset radio group
        self.quality_radio_group.set_app_instance(self)  # Set app reference
        
        if not self.quality_options:
            return
        
        # Deduplicate options by (type, display) to avoid repeated entries
        # that can occur if fetch logic runs more than once.
        seen_keys = set()
        unique_options = []
        for opt in self.quality_options:
            if not isinstance(opt, dict):
                continue
            key = (opt.get('type'), opt.get('display'))
            if key in seen_keys:
                continue
            seen_keys.add(key)
            unique_options.append(opt)
        
        # Filter options based on current download type
        filtered_options = [opt for opt in unique_options if opt.get('type') == self.download_type]
        
        print(f"DEBUG: Creating {len(filtered_options)} radio buttons for {self.download_type}")
        
        # Add radio buttons
        for i, option in enumerate(filtered_options):
            try:
                print(f"DEBUG: Creating radio button {i}: {option}")
                
                radio_button = QualityRadioButton(
                    quality_text=option['display'],
                    size_text=option['size_str'],
                    stream=option['stream']
                )
                
                # Store option data with validation
                if isinstance(option, dict):
                    radio_button.option_data = option
                    print(f"DEBUG: Stored option_data for button {i}")
                else:
                    print(f"ERROR: option is not a dict: {type(option)}")
                    continue
                
                # Add to radio group
                self.quality_radio_group.add_button(radio_button)
                
                self.quality_container.add_widget(radio_button)
                print(f"DEBUG: Added radio button {i} to container")
                
            except Exception as e:
                print(f"ERROR creating radio button {i}: {str(e)}")
                import traceback
                traceback.print_exc()
    

    
    def on_quality_selected(self, instance, value):
        """Handle quality selection"""
        if not value:
            return
        
        # Get the selected option data from the button's stored data
        option_data = None
        if hasattr(instance, 'option_data_temp'):
            option_data = instance.option_data_temp
            # Clean up temporary attribute
            delattr(instance, 'option_data_temp')
        else:
            # Fallback: search through container children
            for child in self.quality_container.children:
                if hasattr(child, 'option_data') and child.state == 'down':
                    option_data = child.option_data
                    break
        
        if not option_data:
            print("DEBUG: No option_data found for selected quality")
            return
        
        try:
            if 'type' not in option_data:
                raise ValueError("option_data missing 'type' key")
            
            self.selected_quality = option_data['display']
            self.selected_stream = option_data['stream']
            
            print(f"DEBUG: Quality selected - {self.selected_quality}")  # Debug output
            print(f"DEBUG: Selected stream - {self.selected_stream}")   # Debug output
            print(f"DEBUG: Option type - {option_data['type']}")       # Debug output
            
            # Enable download button when quality is selected
            self.download_btn.disabled = False
            self.download_enabled = True
            
            # If the stream is None (estimated), we need to find the actual stream when downloading
            if self.selected_stream is None:
                print(f"DEBUG: Stream is None, will find actual stream during download")
                # Note: We'll find the actual stream during download to avoid issues here
                # This prevents the button from being disabled when estimated streams are selected
            else:
                print(f"DEBUG: Stream is available: {self.selected_stream}")
            
            # Always enable download button when quality is selected
            self.download_btn.disabled = False
            self.download_enabled = True
                
        except Exception as e:
            print(f"DEBUG: Error in quality selection: {e}")
            self.status_message = "Error selecting quality"
            self.download_btn.disabled = True
            self.download_enabled = False
    
    def load_thumbnail_thread(self, url, token):
        """Load thumbnail in thread"""
        try:
            if requests is None or BytesIO is None or PILImage is None:
                Clock.schedule_once(lambda dt, t=token: self.set_thumbnail('', token=t))
                return
            url = self._ensure_https(url)
            kwargs = {"timeout": 15 if platform == 'android' else 5}
            try:
                import certifi
                kwargs["verify"] = certifi.where()
            except Exception:
                pass
            response = requests.get(url, **kwargs)
            response.raise_for_status()
            
            pil_image = PILImage.open(BytesIO(response.content))
            # Use a resampling filter that exists on the bundled Pillow version
            if RESAMPLE_LANCZOS is not None:
                pil_image.thumbnail((dp(180), dp(101)), RESAMPLE_LANCZOS)
            else:
                pil_image.thumbnail((dp(180), dp(101)))
            
            # Save thumbnail to an app-private temp location to avoid
            # external storage permission issues.
            if platform == 'android':
                try:
                    from android.storage import app_storage_path
                    base_dir = app_storage_path()
                except Exception:
                    base_dir = os.getcwd()
            else:
                import tempfile
                base_dir = tempfile.gettempdir()
            # Ensure the directory exists before saving the thumbnail file.
            try:
                os.makedirs(base_dir, exist_ok=True)
            except Exception:
                pass
            temp_path = os.path.join(base_dir, 'by_downloader_temp_thumb.jpg')
            pil_image.save(temp_path)
            
            Clock.schedule_once(lambda dt, p=temp_path, t=token: self.set_thumbnail(p, token=t))
        except Exception as e:
            print(f"ERROR loading thumbnail: {e}")
            Clock.schedule_once(lambda dt, t=token: self.set_thumbnail('', token=t))
    
    def set_thumbnail(self, source, token=None):
        """Set thumbnail source (guarded against stale background updates)."""
        try:
            if token is not None and token != getattr(self, '_thumb_request_token', 0):
                return  # stale update from a previous fetch/clear
        except Exception:
            pass

        # Clearing needs to also drop texture, otherwise Kivy can keep showing
        # the last loaded image when source becomes '' on some platforms.
        if not source:
            try:
                self.thumbnail.source = ''
                self.thumbnail.texture = None
            except Exception:
                pass
            return

        self.thumbnail.source = source
    
    def fetch_info_error(self, error_msg):
        """Handle fetch error"""
        # Also print to stdout so it shows up in logcat
        print(f"FETCH_ERROR_UI: {error_msg}")
        self.fetch_status = f"Error: {error_msg[:30]}..."
        self.status_message = "Fetch failed"
        self.download_enabled = False
        self.download_btn.disabled = True
    
    def set_download_type(self, type_val):
        """Set download type (video/audio)"""
        self.download_type = type_val
        
        # Update toggle states
        self.video_toggle.state = 'down' if type_val == 'video' else 'normal'
        self.audio_toggle.state = 'down' if type_val == 'audio' else 'normal'
        
        # Update quality options
        self.update_quality_options()
    
    def set_range_type(self, range_type):
        """Set the download range type (all/custom)"""
        if range_type == "all":
            # Disable range inputs when selecting "All Videos"
            self.range_inputs_layout.opacity = 0
            self.range_inputs_layout.disabled = True
        elif range_type == "custom":
            # Enable range inputs when selecting "Custom Range"
            self.range_inputs_layout.opacity = 1
            self.range_inputs_layout.disabled = False
    
    def get_playlist_videos(self, videos_list):
        """Get the list of videos to download based on range selection"""
        if hasattr(self, 'all_videos_toggle') and self.all_videos_toggle.state == 'down':
            # Download all videos
            return videos_list
        else:
            # Download custom range
            try:
                start_idx = int(self.start_input.text) - 1 if self.start_input.text.strip() else 0
                end_idx_str = self.end_input.text.strip()
                if end_idx_str:
                    end_idx = int(end_idx_str) - 1
                    # Make sure indices are within bounds
                    start_idx = max(0, min(start_idx, len(videos_list) - 1))
                    end_idx = max(start_idx, min(end_idx, len(videos_list) - 1))
                    return videos_list[start_idx:end_idx + 1]
                else:
                    # If end index is not specified, download from start to end
                    start_idx = max(0, min(start_idx, len(videos_list) - 1))
                    return videos_list[start_idx:]
            except ValueError:
                # If there's an error parsing the range, download all videos
                return videos_list
    
    def start_download(self, instance):
        """Start download process"""
        if not self.current_yt_object:
            self.show_error("Download Error", "Please fetch video information first")
            return
        
        print(f"DEBUG: Selected quality = {self.selected_quality}")  # Debug output
        print(f"DEBUG: Selected stream = {self.selected_stream}")   # Debug output
        
        if not self.selected_quality:
            self.show_error("Error", "Please select a quality option")
            return

        # Validate download path and ensure folder exists (single-video path didn't
        # always create the directory, which could crash on Start Download).
        try:
            if not self.download_path or not isinstance(self.download_path, str) or not self.download_path.strip():
                self.show_error("Folder Error", "Please choose a valid download folder.")
                return
            self.download_path = self.download_path.strip()
            self.current_folder = self.download_path
            self.ensure_download_dir()
            if not os.path.isdir(self.download_path):
                self.show_error("Folder Error", f"Download folder does not exist:\n{self.download_path}")
                return
        except Exception as e:
            self.show_error("Folder Error", f"Could not prepare download folder:\n{e}")
            return
        
        # Create download popup
        self.download_popup = DownloadPopup()
        self.download_popup.cancel_btn.bind(on_release=self.cancel_download)
        
        # Start download in thread
        self.download_canceled = False
        self.download_thread = threading.Thread(
            target=self.download_thread_manager,
            daemon=True
        )
        self.download_thread.start()
        
        self.download_popup.open()
    
    def download_thread_manager(self):
        """Manage download process"""
        try:
            if self.is_playlist_mode:
                self.download_playlist()
            else:
                self.download_single_video()
        except Exception as e:
            if not self.download_canceled:
                # IMPORTANT: capture exception message now; Python clears `e`
                # after the except block, so delayed callbacks can't access it.
                msg = str(e)
                Clock.schedule_once(lambda dt, m=msg: self.download_error(m))
        finally:
            Clock.schedule_once(lambda dt: self.download_finished())
    
    def download_single_video(self):
        """Download single video"""
        if self.download_canceled:
            return False
        
        print(f"DEBUG: Starting download with quality: {self.selected_quality}")
        print(f"DEBUG: Download type: {self.download_type}")
        
        # Use selected stream directly
        stream = self.selected_stream
        
        if not stream:
            print(f"DEBUG: Selected stream is None, finding fallback stream")
            # Fallback: find stream based on selected quality
            quality = self.selected_quality
            if self.download_type == 'audio':
                # Look for audio stream with specific bitrate first
                if quality:
                    print(f"DEBUG: Looking for audio stream with bitrate: {quality}")
                    try:
                        stream = self.current_yt_object.streams.filter(only_audio=True, abr=quality).first()
                        print(f"DEBUG: Found audio stream: {stream}")
                    except Exception as e:
                        print(f"DEBUG: Error finding audio stream: {e}")
                        stream = None
                
                # If not found, try to find any audio stream
                if not stream:
                    print(f"DEBUG: No specific audio stream found, getting any audio stream")
                    try:
                        stream = self.current_yt_object.streams.get_audio_only()
                        print(f"DEBUG: Found fallback audio stream: {stream}")
                    except Exception as e:
                        print(f"DEBUG: Error getting fallback audio stream: {e}")
                        stream = None
                    
                # If still not found, get highest quality audio
                if not stream:
                    print(f"DEBUG: No audio stream found, getting highest quality audio")
                    try:
                        stream = self.current_yt_object.streams.filter(only_audio=True).order_by('abr').desc().first()
                        print(f"DEBUG: Found highest quality audio stream: {stream}")
                    except Exception as e:
                        print(f"DEBUG: Error getting highest quality audio: {e}")
                        stream = None
            else:
                # Look for video stream with specific resolution first
                if quality:
                    print(f"DEBUG: Looking for video stream with resolution: {quality}")
                    try:
                        stream = self.current_yt_object.streams.filter(progressive=True, resolution=quality).first()
                        print(f"DEBUG: Found video stream: {stream}")
                    except Exception as e:
                        print(f"DEBUG: Error finding video stream: {e}")
                        stream = None
                
                # If not found, try to get highest resolution
                if not stream:
                    print(f"DEBUG: No specific video stream found, getting highest resolution")
                    try:
                        stream = self.current_yt_object.streams.get_highest_resolution()
                        print(f"DEBUG: Found highest resolution stream: {stream}")
                    except Exception as e:
                        print(f"DEBUG: Error getting highest resolution: {e}")
                        stream = None
        
        if not stream:
            error_msg = f"No suitable stream found for {self.download_type} with quality '{self.selected_quality}'. YouTube may have changed their API or the video may not be available in this quality."
            print(f"DEBUG: {error_msg}")
            Clock.schedule_once(
                lambda dt: self.show_error("Download Error", error_msg)
            )
            return False
        
        print(f"DEBUG: Final stream for download: {stream}")
        print(f"DEBUG: Stream URL: {getattr(stream, 'url', 'No URL available')}")
        
        # Prepare filename
        # Use custom filename if set, otherwise use video title from current_video_info
        if hasattr(self, 'custom_filename') and self.custom_filename:
            filename_base = self.get_safe_filename(self.custom_filename)
        else:
            # Use the video title from current_video_info, fallback to 'video' if not available
            video_title = self.current_video_info.get('title') if self.current_video_info else 'video'
            filename_base = self.get_safe_filename(video_title or 'video')
        
        # Determine file extension
        if self.download_type == 'audio':
            file_ext = 'mp3'
        else:
            file_ext = 'mp4'
        
        filename = f"{filename_base}.{file_ext}"
        print(f"DEBUG: Download filename: {filename}")
        
        # Register progress callback
        try:
            self.current_yt_object.register_on_progress_callback(self.on_progress)
            print("DEBUG: Progress callback registered")
        except Exception as e:
            print(f"DEBUG: Error registering progress callback: {e}")
        
        # Download
        try:
            print(f"DEBUG: Starting download to path: {self.download_path}")
            file_path = stream.download(
                output_path=self.download_path,
                filename=filename
            )
            print(f"DEBUG: Download completed: {file_path}")
            
            Clock.schedule_once(
                lambda dt: self.download_success(file_path)
            )
            return True
        except Exception as e:
            error_msg = f"Download failed: {str(e)}"
            print(f"DEBUG: Download error: {error_msg}")
            # Check for specific errors and provide helpful messages
            if "detected as a bot" in str(e):
                error_msg = "YouTube detected automated access. Please try again in a few minutes or try a different video."
            elif "HTTP Error" in str(e):
                error_msg = "Network error occurred. Please check your internet connection and try again."
            elif "Permission denied" in str(e):
                error_msg = "Permission denied. Please check storage permissions and download folder."
            elif "No space left" in str(e):
                error_msg = "Not enough storage space. Please free up space and try again."
            
            Clock.schedule_once(
                lambda dt: self.download_error(error_msg)
            )
            return False
    
    def download_playlist(self):
        """Download playlist"""
        if not self.current_yt_object:
            return False
        
        # Create playlist folder - use custom filename if available, otherwise use original playlist title
        if hasattr(self, 'custom_filename') and self.custom_filename:
            playlist_title = self.get_safe_filename(self.custom_filename)
        else:
            playlist_title = self.get_safe_filename(self.current_yt_object.title or "playlist")
        
        playlist_path = os.path.join(self.download_path, playlist_title)
        try:
            os.makedirs(playlist_path, exist_ok=True)
        except Exception as e:
            Clock.schedule_once(lambda dt: self.download_error(f"Could not create folder: {e}"))
            return False
        
        # Get videos
        all_videos = list(self.current_yt_object.videos)
        total = len(all_videos)
        
        # Apply range based on user selection
        videos = self.get_playlist_videos(all_videos)
        total_to_download = len(videos)
        
        downloaded = 0
        
        for i, video in enumerate(videos):
            if self.download_canceled:
                break
            
            try:
                # Select stream based on user's quality preference or default
                if self.download_type == 'audio':
                    # For audio, try to match the selected quality or use default
                    if self.selected_quality:
                        stream = video.streams.filter(only_audio=True, abr=self.selected_quality).first()
                    if not stream:
                        stream = video.streams.get_audio_only()
                    if not stream:
                        stream = video.streams.filter(only_audio=True).order_by('abr').desc().first()
                    file_ext = 'mp3'
                else:
                    # For video, try to match the selected quality or use default
                    if self.selected_quality:
                        stream = video.streams.filter(progressive=True, resolution=self.selected_quality).first()
                    if not stream:
                        stream = video.streams.get_highest_resolution()
                    file_ext = 'mp4'
                
                if stream:
                    video.register_on_progress_callback(self.on_progress)
                    
                    # Use the original video title for individual files within the playlist
                    safe_title = self.get_safe_filename(video.title)
                    filename = f"{safe_title}.{file_ext}"
                    
                    stream.download(output_path=playlist_path, filename=filename)
                    downloaded += 1
                    
                    # Update progress
                    progress = (downloaded / total_to_download) * 100
                    Clock.schedule_once(
                        lambda dt, p=progress: self.update_download_progress(p)
                    )
            
            except Exception as e:
                Clock.schedule_once(
                    lambda dt, err=e: self.download_error(f"Error downloading video: {err}")
                )
        
        if not self.download_canceled:
            Clock.schedule_once(
                lambda dt: self.download_success(playlist_path, is_playlist=True, count=downloaded, total=total_to_download)
            )
        
        return True
    
    def on_progress(self, stream, chunk, bytes_remaining):
        """Progress callback"""
        total = stream.filesize
        if total:
            downloaded = total - bytes_remaining
            percentage = (downloaded / total) * 100
            
            Clock.schedule_once(
                lambda dt: self.update_download_progress(percentage, downloaded, total)
            )
    
    def update_download_progress(self, percentage, downloaded=None, total=None):
        """Update download progress in UI"""
        if self.download_popup:
            if downloaded and total:
                downloaded_str = self.format_bytes(downloaded)
                total_str = self.format_bytes(total)
                text = f"{percentage:.1f}% ({downloaded_str}/{total_str})"
            else:
                text = f"{percentage:.1f}%"
            
            self.download_popup.update_progress(percentage, text)
    
    def download_success(self, file_path, is_playlist=False, count=None, total=None):
        """Handle successful download"""
        # Notify Android media scanner so videos appear in the gallery.
        if platform == 'android':
            try:
                from jnius import autoclass
                PythonActivity = autoclass('org.kivy.android.PythonActivity')
                MediaScannerConnection = autoclass('android.media.MediaScannerConnection')
                context = PythonActivity.mActivity
                # scanFile expects a list of paths.
                MediaScannerConnection.scanFile(
                    context,
                    [file_path],
                    None,
                    None
                )
            except Exception as e:
                # Log but do not block the UI on media scan issues.
                print(f"DEBUG: Media scanner notification failed: {e}")

        if self.download_popup:
            self.download_popup.update_progress(100, "100%")
            
            if is_playlist:
                message = f"Playlist download completed!\nDownloaded {count} of {total} videos.\nLocation: {file_path}"
            else:
                try:
                    size = os.path.getsize(file_path) if os.path.exists(file_path) else 0
                    message = f"\n {os.path.basename(file_path)}\nSize: {self.format_bytes(size)}"
                except:
                    message = "Download completed successfully!"
            
            self.status_message = "Download completed!"
            self.download_popup.dismiss()
            self.show_success("Download completed!", message)
    
    def download_error(self, error_msg):
        """Handle download error"""
        if not self.download_canceled:
            self.status_message = "Download failed"
            if self.download_popup:
                self.download_popup.dismiss()
            self.show_error("Download Error", error_msg)
    
    def download_finished(self):
        """Clean up after download"""
        self.download_canceled = False
        self.download_thread = None
    
    def cancel_download(self, instance):
        """Cancel current download"""
        self.download_canceled = True
        if self.download_popup:
            self.download_popup.dismiss()
        self.status_message = "Download canceled"
    
    def clear_all(self, instance):
        """Clear all inputs and selections"""
        self.url_input.text = ""
        self.clear_info()
        if hasattr(self, 'custom_filename'):
            delattr(self, 'custom_filename')
        self.selected_quality = None
        self.selected_stream = None
        self.quality_radio_group = RadioButtonGroup()  # Reset radio group
        self.quality_container.clear_widgets()
        
        # Reset playlist range controls
        if hasattr(self, 'all_videos_toggle'):
            self.all_videos_toggle.state = 'down'
        if hasattr(self, 'custom_range_toggle'):
            self.custom_range_toggle.state = 'normal'
        if hasattr(self, 'range_inputs_layout'):
            self.range_inputs_layout.opacity = 0
            self.range_inputs_layout.disabled = True
        if hasattr(self, 'start_input'):
            self.start_input.text = "1"
        if hasattr(self, 'end_input'):
            self.end_input.text = ""
        if hasattr(self, 'video_count_label'):
            self.video_count_label.text = ""
        
        self.status_message = "Cleared"
    
    def clear_info(self):
        """Clear all information"""
        self.current_yt_object = None
        self.current_video_info = None
        self.quality_options = []
        self.quality_radio_group = RadioButtonGroup()  # Reset radio group
        self.is_playlist_mode = False
        
        self.video_title = ""
        self.video_title_display = ""
        if hasattr(self, 'title_display'):
            self.title_display.text = ""
        # Invalidate any in-flight thumbnail load and hard-clear the image.
        try:
            self._thumb_request_token += 1
        except Exception:
            pass
        try:
            self.set_thumbnail('', token=getattr(self, '_thumb_request_token', None))
        except Exception:
            try:
                self.thumbnail.source = ''
                self.thumbnail.texture = None
            except Exception:
                pass
        self.fetch_status = ""
        self.status_message = "Ready"
        self.download_enabled = False
        self.download_btn.disabled = True
        
        self.playlist_controls.opacity = 0
        self.playlist_controls.disabled = True
        try:
            self.playlist_controls.height = dp(0)
        except Exception:
            pass
    
    def _ensure_https(self, url):
        """Force HTTPS for URLs that use HTTP. Avoids Android cleartext block when possible."""
        if not url or not isinstance(url, str):
            return url
        s = url.strip()
        if s.startswith('http://'):
            return 'https://' + s[7:]
        return s

    def is_valid_youtube_url(self, url):
        """Check if URL is valid YouTube URL (tolerant of mobile/share formats)."""
        if not isinstance(url, str):
            return False, False
        url = url.strip()
        if not url:
            return False, False
        
        # Accept any subdomain (www., m., music., etc.) and common path patterns
        video_pattern = (
            r'(https?://)?([a-zA-Z0-9_-]+\.)?(youtube|youtu)\.(com|be)/'
            r'(watch\?v=|embed/|v/|shorts/|.+\?v=)?([^&=%\?]{11})'
        )
        playlist_pattern = (
            r'(https?://)?([a-zA-Z0-9_-]+\.)?youtube\.com/playlist\?list=([a-zA-Z0-9_-]+)'
        )
        
        is_video = re.match(video_pattern, url) is not None
        is_playlist = re.match(playlist_pattern, url) is not None
        
        # If it's a watch URL that also contains list=, treat as playlist
        if is_video and 'list=' in url and urlparse and parse_qs:
            parsed = urlparse(url)
            params = parse_qs(parsed.query)
            if 'list' in params:
                is_playlist = True
        
        return is_video or is_playlist, is_playlist
    
    def get_safe_filename(self, title):
        """Create safe filename from title (preserves Unicode)"""
        if not title:
            return "video"
        
        # Remove invalid characters but keep Unicode
        # Windows invalid chars: < > : " / \ | ? *
        title = re.sub(r'[<>:"/\\|?*]', '', title)
        # Replace spaces with underscores
        title = title.replace(' ', '_')
        # Remove multiple underscores
        title = re.sub(r'_+', '_', title)
        title = title.strip('_')
        
        # Limit length but preserve Unicode characters
        if len(title.encode('utf-8')) > 200:  # Limit by byte length for filesystem
            title = title[:50]  # Rough limit
        
        return title
    
    def format_bytes(self, bytes_val):
        """Format bytes to human readable"""
        if not bytes_val or not isinstance(bytes_val, (int, float)):
            return "Unknown"
        
        sizes = ['B', 'KB', 'MB', 'GB']
        i = 0
        val = float(bytes_val)
        while val >= 1024 and i < len(sizes) - 1:
            val /= 1024.0
            i += 1
        
        return f"{val:.1f} {sizes[i]}"
    
    def show_error(self, title, message):
        """Show error popup"""
        content = BoxLayout(orientation='vertical', spacing=dp(10), padding=dp(10))
        # Multi-line, wrapping label suitable for mobile screens
        error_label = UnicodeLabel(
            text=message,
            text_size=(dp(250), None),
            halign='left',
            valign='top',
            color=[1, 1, 1, 1]
        )
        error_label.bind(texture_size=error_label.setter('size'))
        content.add_widget(error_label)
        
        btn = CustomButton(text="OK", size_hint_y=None, height=dp(36))  # Slightly smaller height
        content.add_widget(btn)
        
        popup = Popup(
            title=title,
            content=content,
            size_hint=(0.8, 0.3),
            title_color=[1, 0.4, 0.3, 1],
            separator_color=[1, 0.4, 0.3, 1]
        )
        btn.bind(on_release=popup.dismiss)
        popup.open()
    
    def show_success(self, title, message):
        """Show success popup"""
        content = BoxLayout(orientation='vertical', spacing=dp(10), padding=dp(14))

        # Card styling (consistent with DownloadPopup)
        with content.canvas.before:
            _sh_c = Color(*_rgba('#000000', 0.35))
            _sh = RoundedRectangle(pos=(content.x, content.y - dp(3)), size=content.size, radius=[dp(18)])
            _bg_c = Color(*_rgba(BG_SECONDARY, 1.0))
            _bg = RoundedRectangle(pos=content.pos, size=content.size, radius=[dp(18)])
            _bd_c = Color(*_rgba(BORDER_COLOR, 1.0))
            _bd = Line(rounded_rectangle=(content.x, content.y, content.width, content.height, dp(18)), width=1.2)

        def _sync(*_):
            r = dp(18)
            _sh.pos = (content.x, content.y - dp(3))
            _sh.size = content.size
            _bg.pos = content.pos
            _bg.size = content.size
            _bd.rounded_rectangle = (content.x, content.y, content.width, content.height, r)

        content.bind(pos=_sync, size=_sync)

        # Header row with subtle success badge
        header = BoxLayout(size_hint_y=None, height=dp(46), spacing=dp(10))
        badge = BoxLayout(size_hint=(None, None), size=(dp(36), dp(36)))
        with badge.canvas.before:
            _bc = Color(*_rgba(SUCCESS_COLOR, 0.18))
            _br = RoundedRectangle(pos=badge.pos, size=badge.size, radius=[dp(18)])
            _ic = Color(*_rgba(SUCCESS_COLOR, 1.0))
            # Simple checkmark using two lines (crisp at small sizes)
            _l1 = Line(points=[0, 0, 0, 0], width=1.6, cap='round', joint='round')
            _l2 = Line(points=[0, 0, 0, 0], width=1.6, cap='round', joint='round')

        def _sync_badge(*_):
            _br.pos = badge.pos
            _br.size = badge.size
            x, y = badge.pos
            w, h = badge.size
            # Checkmark geometry
            _l1.points = [x + w * 0.28, y + h * 0.52, x + w * 0.44, y + h * 0.34]
            _l2.points = [x + w * 0.44, y + h * 0.34, x + w * 0.72, y + h * 0.64]

        badge.bind(pos=_sync_badge, size=_sync_badge)
        _sync_badge()

        header.add_widget(badge)
        header_text = BoxLayout(orientation='vertical', spacing=dp(1))
        title_lbl = UnicodeLabel(
            text=title or "Download completed",
            size_hint_y=None,
            height=dp(22),
            font_size=sp(14),
            bold=True,
            color=_rgba(TEXT_PRIMARY, 1.0),
            halign='left',
            valign='middle',
        )
        title_lbl.bind(size=title_lbl.setter('text_size'))
        sub_lbl = UnicodeLabel(
            text="Saved to your selected folder.",
            size_hint_y=None,
            height=dp(20),
            font_size=sp(11),
            color=_rgba(TEXT_SECONDARY, 1.0),
            halign='left',
            valign='middle',
        )
        sub_lbl.bind(size=sub_lbl.setter('text_size'))
        header_text.add_widget(title_lbl)
        header_text.add_widget(sub_lbl)
        header.add_widget(header_text)
        content.add_widget(header)

        # Body message
        success_label = UnicodeLabel(
            text=message,
            halign='left',
            valign='top',
            font_size=sp(11),
            color=_rgba(TEXT_PRIMARY, 0.98),
        )
        def _wrap(*_):
            success_label.text_size = (max(0, content.width - dp(28)), None)
        content.bind(width=_wrap)
        _wrap()
        content.add_widget(success_label)

        btn = CustomButton(text="Done", size_hint_y=None, height=dp(36))
        content.add_widget(btn)

        popup = Popup(
            title="",
            content=content,
            size_hint=(0.92, 0.36),
            separator_height=0,
        )
        popup.background = ''
        popup.background_color = [0, 0, 0, 0]
        btn.bind(on_release=popup.dismiss)
        popup.open()
    
    def on_start(self):
        """Called when the app is ready. Request Android permissions here."""
        if platform == 'android':
            try:
                self.request_android_permissions()
            except Exception:
                pass

    def on_pause(self):
        """Handle app pause (Android)"""
        return True

    def on_resume(self):
        """Handle app resume (Android)"""
        pass


if __name__ == '__main__':
    try:
        app = YouTubeDownloaderMobile()
        app.run()
    except Exception as e:
        # Critical error handling for Android startup crashes
        import traceback
        error_msg = f"Fatal startup error: {str(e)}\n{traceback.format_exc()}"
        print(error_msg)
        # Try to show error in a basic way if possible
        try:
            from kivy.app import App
            from kivy.uix.label import Label
            from kivy.uix.boxlayout import BoxLayout
            
            class ErrorApp(App):
                def build(self):
                    layout = BoxLayout(orientation='vertical', padding=20)
                    label = Label(text=error_msg[:500], text_size=(None, None))
                    layout.add_widget(label)
                    return layout
            
            ErrorApp().run()
        except:
            # If even error display fails, just exit
            pass