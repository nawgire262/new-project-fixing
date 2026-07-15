def create_fingerprint(network):
    return {
        "ssid": network.get("ssid", ""),
        "bssid": network.get("bssid", ""),
        "channel": network.get("channel", 0),
        "signal": network.get("signal", 0),
        "security": network.get("security", "Unknown")
    }