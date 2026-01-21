"""mDNS/Bonjour discovery service for printer advertisement."""

import socket
import logging
from typing import Optional

from zeroconf import Zeroconf, ServiceInfo

logger = logging.getLogger(__name__)


class PrinterDiscoveryService:
    """Advertises the print capture server via mDNS/Bonjour."""

    def __init__(self, port: int = 9100, printer_name: str = "Print Capture Server"):
        """
        Initialize the discovery service.

        Args:
            port: TCP port the capture server listens on
            printer_name: Human-readable name for the printer
        """
        self.port = port
        self.printer_name = printer_name
        self.zeroconf: Optional[Zeroconf] = None
        self.service_info: Optional[ServiceInfo] = None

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
        Start advertising the printer via mDNS.

        Returns:
            True if successful, False otherwise
        """
        try:
            local_ip = self.get_local_ip()
            hostname = socket.gethostname()

            # Create service info for RAW printing (port 9100)
            # Using _pdl-datastream._tcp which is the standard for RAW/JetDirect
            self.service_info = ServiceInfo(
                "_pdl-datastream._tcp.local.",
                f"{self.printer_name}._pdl-datastream._tcp.local.",
                addresses=[socket.inet_aton(local_ip)],
                port=self.port,
                properties={
                    "txtvers": "1",
                    "qtotal": "1",
                    "pdl": "application/pdf,application/postscript,application/vnd.hp-pcl",
                    "ty": self.printer_name,
                    "product": "(Print Capture Server)",
                    "note": "Captures print jobs for analysis",
                    "priority": "50",
                    "adminurl": f"http://{local_ip}:{self.port}/",
                },
                server=f"{hostname}.local.",
            )

            # Also register as IPP printer for broader compatibility
            self.ipp_service_info = ServiceInfo(
                "_ipp._tcp.local.",
                f"{self.printer_name}._ipp._tcp.local.",
                addresses=[socket.inet_aton(local_ip)],
                port=self.port,
                properties={
                    "txtvers": "1",
                    "qtotal": "1",
                    "pdl": "application/pdf,application/postscript,application/vnd.hp-pcl",
                    "ty": self.printer_name,
                    "product": "(Print Capture Server)",
                    "rp": "ipp/print",
                    "priority": "50",
                },
                server=f"{hostname}.local.",
            )

            # Start Zeroconf and register service
            self.zeroconf = Zeroconf()
            self.zeroconf.register_service(self.service_info)
            self.zeroconf.register_service(self.ipp_service_info)

            logger.info(f"mDNS discovery started - advertising '{self.printer_name}' at {local_ip}:{self.port}")
            print(f"[mDNS] Advertising printer as '{self.printer_name}'")
            print(f"[mDNS] Service types: _pdl-datastream._tcp, _ipp._tcp")

            return True

        except Exception as e:
            logger.error(f"Failed to start mDNS discovery: {e}")
            print(f"[mDNS] Failed to start: {e}")
            return False

    def stop(self):
        """Stop the mDNS advertisement."""
        if self.zeroconf:
            if self.service_info:
                self.zeroconf.unregister_service(self.service_info)
            if hasattr(self, 'ipp_service_info') and self.ipp_service_info:
                self.zeroconf.unregister_service(self.ipp_service_info)
            self.zeroconf.close()
            logger.info("mDNS discovery stopped")
            print("[mDNS] Discovery service stopped")


def main():
    """Run the discovery service standalone."""
    import time

    logging.basicConfig(level=logging.INFO)

    service = PrinterDiscoveryService()
    if service.start():
        print("\nPrinter is now discoverable on the network.")
        print("Press Ctrl+C to stop.\n")
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            pass
        finally:
            service.stop()


if __name__ == "__main__":
    main()
