"""Tests for format detection."""

import pytest
from src.format_detector import FormatDetector


class TestFormatDetector:
    """Test suite for FormatDetector class."""

    def setup_method(self):
        """Set up test fixtures."""
        self.detector = FormatDetector()

    def test_detect_pdf(self):
        """Test PDF detection."""
        pdf_data = b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n"
        result = self.detector.identify(pdf_data)

        assert result["format"] == "PDF"
        assert result["extension"] == ".pdf"
        assert result["confidence"] == "high"
        assert result["size"] == len(pdf_data)
        assert "version" in result["details"]

    def test_detect_postscript(self):
        """Test PostScript detection."""
        ps_data = b"%!PS-Adobe-3.0\n%%Creator: Test\n"
        result = self.detector.identify(ps_data)

        assert result["format"] == "PostScript"
        assert result["extension"] == ".ps"
        assert result["confidence"] == "high"
        assert "version" in result["details"]

    def test_detect_pcl(self):
        """Test PCL detection."""
        pcl_data = b"\x1b\x45\x1b&l26A"  # Reset + A4 paper
        result = self.detector.identify(pcl_data)

        assert result["format"] == "PCL_Reset"
        assert result["extension"] == ".pcl"
        assert result["confidence"] == "high"

    def test_detect_pjl(self):
        """Test PJL detection."""
        pjl_data = b"@PJL ENTER LANGUAGE=PCL\n"
        result = self.detector.identify(pjl_data)

        assert result["format"] == "PJL"
        assert result["extension"] == ".pjl"
        assert result["confidence"] == "high"

    def test_detect_text(self):
        """Test plain text detection."""
        text_data = b"This is plain text content.\nLine 2.\n"
        result = self.detector.identify(text_data)

        assert result["format"] == "text"
        assert result["extension"] == ".txt"
        assert result["confidence"] == "medium"
        assert "preview" in result["details"]

    def test_detect_unknown(self):
        """Test unknown binary format."""
        binary_data = b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"
        result = self.detector.identify(binary_data)

        assert result["format"] == "unknown"
        assert result["extension"] == ".bin"
        assert result["confidence"] == "low"
        assert "first_bytes" in result["details"]

    def test_detect_empty(self):
        """Test empty data."""
        result = self.detector.identify(b"")

        assert result["format"] == "empty"
        assert result["size"] == 0
