print("MP network")

STA_IF: int = 0
AP_IF: int = 1

STAT_IDLE: int = 1000
STAT_CONNECTING: int = 1001
STAT_WRONG_PASSWORD: int = 1002
STAT_NO_AP_FOUND: int = 1003
STAT_CONNECT_FAIL: int = 1004
STAT_GOT_IP: int = 1005


class AbstractNIC:
    """
    Base class matching MicroPython's network.AbstractNIC specification.
    Uses only built-in types so it runs natively inside MicroPython with zero imports.
    """

    def active(self, is_active: bool | None = None) -> bool | None:
        """Activate or deactivate the network interface, or query current state."""
        raise NotImplementedError

    def connect(
        self,
        service_id: str | bytes | None = None,
        key: str | bytes | None = None,
        *,
        bssid: bytes | None = None,
        **kwargs: object,
    ) -> None:
        """Connect the interface to a network."""
        raise NotImplementedError

    def disconnect(self) -> None:
        """Disconnect from the currently connected network."""
        raise NotImplementedError

    def isconnected(self) -> bool:
        """Return True if connected to a network and able to send/receive traffic."""
        raise NotImplementedError

    def status(self, param: str | None = None) -> object:
        """Query dynamic status information of the interface."""
        raise NotImplementedError

    def ifconfig(
        self, config: tuple[str, str, str, str] | None = None
    ) -> tuple[str, str, str, str] | None:
        """Get or set IP-level network interface parameters: (ip, subnet, gateway, dns)."""
        raise NotImplementedError

    def config(self, *args: str, **kwargs: object) -> object:
        """Get or set general network interface parameters."""
        raise NotImplementedError

    def scan(self, *args: object, **kwargs: dict[str, object]) -> object:
        """Scan for the available network services/connections."""
        raise NotImplementedError

    pass # AbstractNIC

class _BaseWLANInterface(AbstractNIC):
    """Shared behavior for STA and AP wireless interfaces."""

    def __init__(self, mac: bytes, default_ifconfig: tuple[str, str, str, str]) -> None:
        self._is_active: bool = False
        self._is_connected: bool = False
        self._status: int = STAT_IDLE
        self._ifconfig: tuple[str, str, str, str] = default_ifconfig
        self._config: dict[str, object] = {
            "mac": mac,
            "ssid": "",
            "security": 0,
            "key": "",
            "hostname": "micropython",
            "txpower": 20,
            "pm": 0,
            "protocol": 0,
            "bandwidth": 0,
        }

    def active(self, is_active: bool | None = None) -> bool | None:
        if is_active is None:
            return self._is_active
        self._is_active = bool(is_active)
        if not self._is_active:
            self._is_connected = False
            self._status = STAT_IDLE
        return None

    def isconnected(self) -> bool:
        return self._is_connected

    def status(self, param: str | None = None) -> object:
        if param is None:
            return self._status
        raise ValueError("unknown status param")

    def ifconfig(
        self, config: tuple[str, str, str, str] | None = None
    ) -> tuple[str, str, str, str] | None:
        if config is None:
            return self._ifconfig
        if len(config) != 4:
            raise ValueError("ifconfig tuple must have 4 elements")
        self._ifconfig = config
        return None

    def config(self, *args: str, **kwargs: object) -> object:
        if args:
            if len(args) > 1 or kwargs:
                raise TypeError("can only query one param at a time")

            _param = args[0]
            if not isinstance(_param, str):
                raise TypeError("param name must be a string")
            if _param not in self._config:
                raise ValueError("unknown config param")

            return self._config[_param]

        if not kwargs:
            raise TypeError("expected at least one parameter")

        for _key, _value in kwargs.items():
            if _key not in self._config:
                raise ValueError("unknown config param")
            if _key == "mac":
                raise ValueError("mac address is read-only")
            if _key == "ssid" and isinstance(_value, bytes):
                _value = _value.decode("utf-8")

            self._config[_key] = _value

        return None

    def scan(self, *args: object, **kwargs: dict[str, object]) -> list[tuple[bytes, bytes, int, int, int, int]]:
        """
        Scan for available wireless networks.
        Returns a list of tuples: (ssid, bssid, channel, rssi, security, hidden).
        """
        if not self._is_active:
            raise OSError("Wifi Internal Error")

        # Fictive discovered networks: (ssid, bssid, channel, rssi, security, hidden)
        _networks = [
            (b"HomeWiFi_5G", b"\xaa\xbb\xcc\x11\x22\x33", 6, -48, 3, 0),
            (b"CoffeeShop_Free", b"\xaa\xbb\xcc\x44\x55\x66", 1, -67, 0, 0),
            (b"IoT_Backbone", b"\xaa\xbb\xcc\x77\x88\x99", 11, -74, 4, 0),
            (b"", b"\xaa\xbb\xcc\xaa\xbb\xcc", 6, -81, 3, 1),
        ]

        _results = []
        for _net in _networks:
            _results.append(_net)

        return _results

    pass # _BaseWLANInterface


class _STAInterface(_BaseWLANInterface):
    """Station (client) interface implementation (STA_IF)."""

    def __init__(self) -> None:
        super().__init__(
            mac=b"\x02\x00\x00\x00\x00\x01",
            default_ifconfig=("0.0.0.0", "0.0.0.0", "0.0.0.0", "0.0.0.0"),
        )
        self._config["reconnects"] = -1

    def connect(
        self,
        service_id: str | bytes | None = None,
        key: str | bytes | None = None,
        *,
        bssid: bytes | None = None,
        **kwargs: object,
    ) -> None:
        if not self._is_active:
            raise OSError("Wifi Internal Error")

        if isinstance(service_id, bytes):
            service_id = service_id.decode("utf-8")
        if isinstance(key, bytes):
            key = key.decode("utf-8")

        if service_id is not None:
            self._config["ssid"] = service_id
        if key is not None:
            self._config["key"] = key

        self._status = STAT_GOT_IP
        self._is_connected = True
        if self._ifconfig[0] == "0.0.0.0":
            self._ifconfig = ("192.168.1.100", "255.255.255.0", "192.168.1.1", "8.8.8.8")

    def disconnect(self) -> None:
        self._is_connected = False
        self._status = STAT_IDLE

    def status(self, param: str | None = None) -> object:
        if param == "rssi":
            return -55 if self._is_connected else 0
        return super().status(param)

    pass # _STAInterface


class _APInterface(_BaseWLANInterface):
    """Access Point interface implementation (AP_IF)."""

    def __init__(self) -> None:
        super().__init__(
            mac=b"\x02\x00\x00\x00\x00\x02",
            default_ifconfig=("192.168.4.1", "255.255.255.0", "192.168.4.1", "0.0.0.0"),
        )
        self._config["ssid"] = "MicroPython-AP"
        self._config["channel"] = 1
        self._config["hidden"] = False

    def connect(
        self,
        service_id: str | bytes | None = None,
        key: str | bytes | None = None,
        *,
        bssid: bytes | None = None,
        **kwargs: object,
    ) -> None:
        raise OSError("AP interface cannot connect to an external network")

    def disconnect(self) -> None:
        raise OSError("AP interface does not support disconnect")

    def scan(self, *args: object, **kwargs: dict[str, object]) -> list[tuple[bytes, bytes, int, int, int, int]]:
        raise OSError("AP interface does not support scan")

    def status(self, param: str | None = None) -> object:
        if param == "stations":
            return []  # List of connected client MACs in AP mode
        return super().status(param)

    pass # _APInterface


class WLAN:
    """
    Factory matching MicroPython's network.WLAN(interface_id).
    Returns the singleton STA_IF or AP_IF instance.
    """

    IF_STA: int = 0
    IF_AP: int = 1

    _instances: dict[int, _BaseWLANInterface] = {}

    def __new__(cls, interface_id: int, **kwargs: object) -> _BaseWLANInterface:
        if interface_id not in (cls.IF_STA, cls.IF_AP):
            raise ValueError("invalid WLAN interface_id")

        if interface_id not in cls._instances:
            if interface_id == cls.IF_STA:
                cls._instances[interface_id] = _STAInterface()
            else:
                cls._instances[interface_id] = _APInterface()

        return cls._instances[interface_id]

    pass # WLAN