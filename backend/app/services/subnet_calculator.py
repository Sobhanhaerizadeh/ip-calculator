import ipaddress


def calculate_subnet(cidr):
    network = ipaddress.ip_network(cidr, strict=False)

    if network.num_addresses <= 2:
        first_host = network.network_address
        last_host = network.broadcast_address
        usable_hosts = network.num_addresses
    else:
        first_host = network.network_address + 1
        last_host = network.broadcast_address - 1
        usable_hosts = network.num_addresses - 2

    return {
        "networkAddress": str(network.network_address),
        "broadcastAddress": str(network.broadcast_address),
        "subnetMask": str(network.netmask),
        "wildcardMask": str(network.hostmask),
        "firstUsableHost": str(first_host),
        "lastUsableHost": str(last_host),
        "totalAddresses": network.num_addresses,
        "usableHosts": usable_hosts,
    }