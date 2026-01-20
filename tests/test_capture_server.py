"""Tests for capture server."""

import socket
from pathlib import Path

import pytest
from src.capture_server import CaptureServer


class MockSocket:
    """Mock socket for testing."""

    def __init__(self, data: bytes):
        self.data = data
        self.position = 0
        self.closed = False

    def recv(self, size: int) -> bytes:
        """Mock recv that returns data in chunks."""
        if self.position >= len(self.data):
            return b""

        chunk = self.data[self.position : self.position + size]
        self.position += size
        return chunk

    def settimeout(self, timeout: float):
        """Mock settimeout."""
        pass

    def close(self):
        """Mock close."""
        self.closed = True


class TestCaptureServer:
    """Test suite for CaptureServer class."""

    def test_init(self, tmp_path):
        """Test server initialization."""
        server = CaptureServer(port=9100, output_dir=str(tmp_path / "captured"))

        assert server.port == 9100
        assert server.output_dir.exists()
        assert server.detector is not None

    def test_get_local_ip(self):
        """Test local IP detection."""
        server = CaptureServer()
        ip = server.get_local_ip()

        # Should return a valid IP address
        assert isinstance(ip, str)
        parts = ip.split(".")
        assert len(parts) == 4
        assert all(part.isdigit() for part in parts)

    def test_handle_connection_pdf(self, tmp_path):
        """Test handling a PDF print job."""
        server = CaptureServer(output_dir=str(tmp_path / "captured"))

        pdf_data = b"%PDF-1.4\n%Test PDF content\n"
        mock_socket = MockSocket(pdf_data)
        address = ("192.168.1.50", 12345)

        server.handle_connection(mock_socket, address)

        # Check that file was saved
        saved_files = list(server.output_dir.glob("*.pdf"))
        assert len(saved_files) == 1

        # Check content
        with open(saved_files[0], "rb") as f:
            assert f.read() == pdf_data

        # Check socket was closed
        assert mock_socket.closed

    def test_handle_connection_postscript(self, tmp_path):
        """Test handling a PostScript print job."""
        server = CaptureServer(output_dir=str(tmp_path / "captured"))

        ps_data = b"%!PS-Adobe-3.0\n%%Test PostScript\n"
        mock_socket = MockSocket(ps_data)
        address = ("192.168.1.51", 12346)

        server.handle_connection(mock_socket, address)

        # Check that file was saved with .ps extension
        saved_files = list(server.output_dir.glob("*.ps"))
        assert len(saved_files) == 1

        # Check content
        with open(saved_files[0], "rb") as f:
            assert f.read() == ps_data
