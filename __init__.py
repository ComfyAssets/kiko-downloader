"""
Kiko Downloader - ComfyUI Custom Node for Model Downloads

A standalone ComfyUI custom node for downloading models from:
- CivitAI
- HuggingFace
- Custom/Direct URLs
"""

from .kiko_downloader import NODE_CLASS_MAPPINGS, NODE_DISPLAY_NAME_MAPPINGS

# ComfyUI expects these at module level
__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]

# Print startup message
print("\n[Kiko Downloader] Model Downloader node loaded")
print("[Kiko Downloader] Supports: CivitAI, HuggingFace, Custom URLs\n")
