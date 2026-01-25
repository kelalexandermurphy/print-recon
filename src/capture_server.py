"""TCP server for capturing print jobs."""

import logging
import socket
from datetime import datetime
from pathlib import Path
from typing import Optional

from src.format_detector import FormatDetector

try:
    from src.discovery_service import PrinterDiscoveryService
    MDNS_AVAILABLE = True
except ImportError:
    MDNS_AVAILABLE = False

try:
    from src.wsd_discovery_service import WSDPrinterDiscovery, WSDISCOVERY_AVAILABLE
    WSD_AVAILABLE = WSDISCOVERY_AVAILABLE
except ImportError:
    WSD_AVAILABLE = False

logger = logging.getLogger(__name__)


class CaptureServer:
    """TCP server that captures incoming print jobs."""

    def __init__(self, port: int = 9100, output_dir: str = "captured", enable_discovery: bool = True):
        """
        Initialize the capture server.

        Args:
            port: TCP port to listen on (default 9100 for RAW printing)
            output_dir: Directory to save captured jobs
            enable_discovery: Enable mDNS/Bonjour discovery (default True)
        """
        self.port = port
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.detector = FormatDetector()
        self.server_socket = None
        self.enable_discovery = enable_discovery
        self.mdns_service = None
        self.wsd_service = None

    def get_local_ip(self) -> str:
        """Get the local IP address for printer configuration."""
        try:
            # Create a socket to determine local IP
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            s.close()
            return ip
        except Exception:
            return "127.0.0.1"

    def handle_connection(self, client_socket: socket.socket, address: tuple) -> None:
        """
        Handle an incoming print job connection.

        Args:
            client_socket: Connected client socket
            address: Client address tuple (ip, port)
        """
        try:
            logger.info(f"Connection from {address[0]}:{address[1]}")
            print(f"\n[Connection from {address[0]}]")

            # Receive all data
            data = b""
            client_socket.settimeout(5.0)  # 5 second timeout for recv

            while True:
                try:
                    chunk = client_socket.recv(4096)
                    if not chunk:
                        break
                    data += chunk
                except socket.timeout:
                    # No more data coming
                    break

            if not data:
                logger.warning(f"No data received from {address[0]}")
                print("[No data received]")
                return

            # Detect format
            format_info = self.detector.identify(data)

            # Generate filename with timestamp
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            extension = format_info["extension"]
            filename = self.output_dir / f"{timestamp}_{address[0]}{extension}"

            # Save to file
            with open(filename, "wb") as f:
                f.write(data)

            # Log results
            logger.info(
                f"Captured {len(data)} bytes from {address[0]} - "
                f"Format: {format_info['format']} ({format_info['confidence']} confidence) - "
                f"Saved to: {filename}"
            )

            print(f"[Received {len(data):,} bytes]")
            print(
                f"[Format detected: {format_info['format']} ({format_info['confidence']} confidence)]"
            )
            print(f"[Saved to: {filename}]")

            if format_info.get("details"):
                print(f"[Details: {format_info['details']}]")

        except Exception as e:
            logger.error(f"Error handling connection from {address}: {e}")
            print(f"[Error: {e}]")

        finally:
            client_socket.close()

    def run(self) -> None:
        """Start the capture server and listen for connections."""
        try:
            # Create server socket
            self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

            # Bind to all interfaces
            self.server_socket.bind(("0.0.0.0", self.port))
            self.server_socket.listen(5)

            local_ip = self.get_local_ip()

            print("\n" + "=" * 50)
            print("PRINT JOB CAPTURE SERVER")
            print("=" * 50)
            print(f"\nConfigure your instruments to print to:")
            print(f"  -> {local_ip}:{self.port}")
            print(f"\nSaving captured jobs to: {self.output_dir.absolute()}")

            # Start discovery services
            if self.enable_discovery:
                print("\n[Discovery Services]")

                # Start WS-Discovery (for Windows native discovery)
                if WSD_AVAILABLE:
                    self.wsd_service = WSDPrinterDiscovery(port=self.port)
                    if self.wsd_service.start():
                        print("[OK] WS-Discovery active (Windows native)")
                    else:
                        print("[--] WS-Discovery failed to start")
                else:
                    print("[--] WS-Discovery unavailable (pip install WSDiscovery)")

                # Start mDNS/Bonjour (for macOS/Linux/Bonjour-enabled Windows)
                if MDNS_AVAILABLE:
                    self.mdns_service = PrinterDiscoveryService(port=self.port)
                    if self.mdns_service.start():
                        print("[OK] mDNS/Bonjour active (Apple/Linux)")
                    else:
                        print("[--] mDNS/Bonjour failed to start")
                else:
                    print("[--] mDNS/Bonjour unavailable (pip install zeroconf)")
            else:
                print("\n[Discovery services disabled]")

            print(f"\nWaiting for print jobs... (Ctrl+C to stop)\n")

            logger.info(
                f"Server listening on 0.0.0.0:{self.port} (advertise as {local_ip}:{self.port})"
            )

            while True:
                try:
                    client_socket, address = self.server_socket.accept()
                    self.handle_connection(client_socket, address)
                except KeyboardInterrupt:
                    print("\n\n[Server stopped by user]")
                    break
                except Exception as e:
                    logger.error(f"Error accepting connection: {e}")
                    print(f"[Error: {e}]")

        finally:
            # Stop discovery services
            if self.wsd_service:
                self.wsd_service.stop()
            if self.mdns_service:
                self.mdns_service.stop()
            if self.server_socket:
                self.server_socket.close()
                logger.info("Server stopped")


def main():
    """Main entry point."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers=[logging.FileHandler("capture_server.log"), logging.StreamHandler()],
    )

    server = CaptureServer(port=9100)
    server.run()


if __name__ == "__main__":
    main()
