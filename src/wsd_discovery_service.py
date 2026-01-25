"""WS-Discovery service for Windows printer discovery.

This module implements WS-Discovery protocol to make the print capture
server discoverable by Windows devices without requiring Bonjour.

WS-Discovery uses:
- UDP port 3702
- Multicast address 239.255.255.250
- SOAP-over-UDP protocol
"""

import logging
import socket
import uuid
from typing import Optional

logger = logging.getLogger(__name__)

# Try to import WSDiscovery library
try:
    from wsdiscovery.publishing import ThreadedWSPublishing
    from wsdiscovery import QName, Scope
    WSDISCOVERY_AVAILABLE = True
except ImportError:
    WSDISCOVERY_AVAILABLE = False
    logger.warning("WSDiscovery library not installed. Run: pip install WSDiscovery")


class WSDPrinterDiscovery:
    """Advertises the print capture server via WS-Discovery for Windows."""

    # WS-Discovery namespaces for printer devices
    NS_DEVICE_PROFILE = "http://schemas.xmlsoap.org/ws/2006/02/devprof"
    NS_PRINT = "http://schemas.microsoft.com/windows/2006/08/wdp/print"
    NS_PNPX = "http://schemas.microsoft.com/windows/pnpx/2005/10"

    def __init__(self, port: int = 9100, printer_name: str = "Print Capture Server"):
        """
        Initialize WS-Discovery service.

        Args:
            port: TCP port the capture server listens on
            printer_name: Human-readable name for the printer
        """
        self.port = port
        self.printer_name = printer_name
        self.publisher: Optional[ThreadedWSPublishing] = None
        self.device_uuid = str(uuid.uuid4())

    def get_local_ip(self) -> str:
        """Get the local IP address."""
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            s.close()
            return ip
        except Exception:
            return "127.0.0.1"

    def start(self) -> bool:
        """
        Start WS-Discovery advertisement.

        Returns:
            True if successful, False otherwise
        """
        if not WSDISCOVERY_AVAILABLE:
            logger.error("WSDiscovery library not available")
            print("[WSD] WSDiscovery library not installed")
            print("[WSD] Run: pip install WSDiscovery")
            return False

        try:
            local_ip = self.get_local_ip()

            # Define device types for printer
            # wsdp:Device - base WS-Discovery device
            device_type = QName(self.NS_DEVICE_PROFILE, "Device")
            # wprt:PrinterServiceType - printer service
            printer_type = QName(self.NS_PRINT, "PrinterServiceType")

            # Define scopes (helps Windows categorize the device)
            scope_printer = Scope("http://schemas.microsoft.com/windows/2006/08/wdp/print/PrinterServiceType")

            # Transport addresses - where to connect for printing
            # For RAW printing, we advertise the TCP endpoint
            xaddrs = [
                f"http://{local_ip}:{self.port}/wsd",
            ]

            # Start the publisher
            self.publisher = ThreadedWSPublishing()
            self.publisher.start()

            # Publish the printer service
            self.publisher.publishService(
                types=[device_type, printer_type],
                scopes=[scope_printer],
                xAddrs=xaddrs
            )

            logger.info(f"WS-Discovery started - advertising '{self.printer_name}' at {local_ip}:{self.port}")
            print(f"[WSD] Advertising printer via WS-Discovery")
            print(f"[WSD] Device UUID: urn:uuid:{self.device_uuid}")
            print(f"[WSD] Address: {local_ip}:{self.port}")

            return True

        except Exception as e:
            logger.error(f"Failed to start WS-Discovery: {e}")
            print(f"[WSD] Failed to start: {e}")
            return False

    def stop(self):
        """Stop WS-Discovery advertisement."""
        if self.publisher:
            try:
                self.publisher.stop()
                logger.info("WS-Discovery stopped")
                print("[WSD] Discovery service stopped")
            except Exception as e:
                logger.error(f"Error stopping WS-Discovery: {e}")


def main():
    """Run WS-Discovery service standalone for testing."""
    import time

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    if not WSDISCOVERY_AVAILABLE:
        print("WSDiscovery library not installed.")
        print("Install with: pip install WSDiscovery")
        return

    service = WSDPrinterDiscovery()
    if service.start():
        print("\nPrinter is now discoverable via WS-Discovery.")
        print("Windows devices should see it in 'Devices and Printers'.")
        print("Press Ctrl+C to stop.\n")
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            pass
        finally:
            service.stop()
    else:
        print("Failed to start WS-Discovery service.")


if __name__ == "__main__":
    main()
