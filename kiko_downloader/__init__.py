"""Kiko Downloader - Model downloader for ComfyUI

Downloads models from CivitAI, HuggingFace, and custom URLs.
"""

from .node import ModelDownloaderNode
from .detector import URLDetector, DownloaderType
from .base import BaseDownloader
from .civitai import CivitAIDownloader
from .huggingface import HuggingFaceDownloader
from .custom import CustomDownloader

__all__ = [
    "ModelDownloaderNode",
    "URLDetector",
    "DownloaderType",
    "BaseDownloader",
    "CivitAIDownloader",
    "HuggingFaceDownloader",
    "CustomDownloader",
]

# Node registration for ComfyUI
NODE_CLASS_MAPPINGS = {"KikoModelDownloader": ModelDownloaderNode}

NODE_DISPLAY_NAME_MAPPINGS = {"KikoModelDownloader": "Model Downloader"}
