"""Format detection for captured print jobs."""

import logging
from pathlib import Path
from typing import Dict, Optional

logger = logging.getLogger(__name__)


class FormatDetector:
    """Detects print job format from magic bytes and content analysis."""

    # Format signatures (magic bytes)
    SIGNATURES = {
        "PDF": {
            "magic": b"%PDF-",
            "extension": ".pdf",
            "description": "Portable Document Format",
        },
        "PostScript": {
            "magic": b"%!PS-Adobe",
            "extension": ".ps",
            "description": "Adobe PostScript",
        },
        "PostScript_Generic": {
            "magic": b"%!",
            "extension": ".ps",
            "description": "PostScript (Generic)",
        },
        "PCL_Reset": {
            "magic": b"\x1b\x45",
            "extension": ".pcl",
            "description": "PCL Reset Command",
        },
        "PCL_UEL": {
            "magic": b"\x1b%-12345X",
            "extension": ".pcl",
            "description": "PCL Universal Exit Language",
        },
        "PJL": {
            "magic": b"@PJL",
            "extension": ".pjl",
            "description": "Printer Job Language",
        },
    }

    def identify(self, data: bytes) -> Dict:
        """
        Identify the format of print job data.

        Args:
            data: Raw bytes from print job

        Returns:
            Dictionary with format information:
            {
                'format': str,          # Detected format name
                'extension': str,       # Recommended file extension
                'confidence': str,      # 'high', 'medium', 'low'
                'description': str,     # Human-readable description
                'size': int,           # Size in bytes
                'details': dict        # Additional format-specific details
            }
        """
        if not data:
            return {
                "format": "empty",
                "extension": ".bin",
                "confidence": "high",
                "description": "Empty file",
                "size": 0,
                "details": {},
            }

        # Check for known signatures
        for format_name, sig_info in self.SIGNATURES.items():
            if data.startswith(sig_info["magic"]):
                details = self._analyze_format(format_name, data)
                return {
                    "format": format_name,
                    "extension": sig_info["extension"],
                    "confidence": "high",
                    "description": sig_info["description"],
                    "size": len(data),
                    "details": details,
                }

        # Check for plain text
        if self._is_text(data[:1024]):
            return {
                "format": "text",
                "extension": ".txt",
                "confidence": "medium",
                "description": "Plain text",
                "size": len(data),
                "details": {"preview": data[:200].decode("utf-8", errors="replace")},
            }

        # Unknown binary format
        return {
            "format": "unknown",
            "extension": ".bin",
            "confidence": "low",
            "description": "Unknown binary format",
            "size": len(data),
            "details": {"first_bytes": data[:32].hex()},
        }

    def _is_text(self, data: bytes) -> bool:
        """Check if data appears to be text."""
        try:
            data.decode("utf-8")
            return True
        except UnicodeDecodeError:
            # Check for common text characters
            text_chars = sum(1 for b in data if 32 <= b <= 126 or b in (9, 10, 13))
            return text_chars / len(data) > 0.9 if data else False

    def _analyze_format(self, format_name: str, data: bytes) -> dict:
        """Extract format-specific details."""
        details = {}

        if format_name.startswith("PDF"):
            # Try to extract PDF version
            try:
                header = data[:20].decode("utf-8", errors="ignore")
                if "PDF-" in header:
                    version = header.split("PDF-")[1].split()[0]
                    details["version"] = version
            except:
                pass

        elif format_name.startswith("PostScript"):
            # Try to extract PS version
            try:
                header = data[:50].decode("utf-8", errors="ignore")
                if "PS-Adobe-" in header:
                    version = header.split("PS-Adobe-")[1].split()[0]
                    details["version"] = version
            except:
                pass

        return details
