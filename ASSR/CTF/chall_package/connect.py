import socket

HOST = "127.17.0.1"
PORT = 2505

data_stamp = (
    b"VER::\x02;\nTARGETSYSTEM::ILLUMINATISYS;\nLOADS;\n"
    b"LOAD1::1.2::\xc3\x99\x05Wc\x00\x1d\xe3`\x07Z\x0e;a\xe7\xe7\x8b\n\xd2\xb3\xec\x04\xe0\x14k\xadI\xcf\xd4\xa5\xbcZ\xc0\xf4\xba+\xa4\xd7\x0e\x04jYt\xf6\xb8\xe1\xed\xd2\xc4\x7ff\x0bm\xca\xea,.\xe5\xb9'\xe8\x90\n{\x9cu\xad#\xa3\xb7\xb7\xfbo\x0b\\\xf9<\xdd\"/\xa0\\\x9d\xfe\xf1SS\xd2N\xba\x94{\xde\xe9\xf4)\xd2\xa2\x90\xcc;\n"
    b"LOAD2::1.5::\xb1\x86\x10\x83\xe7,\x9a/\xe3=\xe7(3R\x7f\xc3\x96\xb8\xcdkg80\x8a\xf7v\xb2\xa5,1\r\x0bwv\xef\xa6x\xfd\xafu\xbfK\xc4 V\xe4\xfb}\xc7\xe0\x8c\xbe`\xd7j\xcb\x82s\xe6f\x0e\xf8\xdb=\xf2\xdb\xd1]3\xdd\x92\x8d\xbfj\x8d\x9b\x7f\xc2P\xf1o/E\xb3<\x87WeU\x93\x04\x95\xac`B\x99%Q\xdb\x8d;\n"
    b"LOAD3::1.0::x.\xf4\xba\xae\xcbX\x96N\xd0v\xb8\xbeb\x1b\x05O\x83`8\x10LINa\xbdB\xde\x82\xfc\x17\xf7\xea\xaf\xb8Z\x8f\x94agb\xb0OMt\xe4\xb4\xceS\x98\xf1\xdap\xa0\xdb\xf4\x01[\x1cX\xbe{\xcdX\xb1\xbf\xc3\xc2\x7f';\xc7H`\x02 \x96\xc0N\xa1\x10\xa1q\x92\x00'\xf8x\xfc@]\xbb\x91]wi\x1c\xf47U;\n"
    b"END_LOADS;\n"
    b"DIGEST::\x00\xd3K\xdb\xb1`\x0e\xc8\x02\x98\xaah\xfe\x13\xf7[\xc8\x19\x85\xfc\x06\x88\xb3\xc3\xe9H\xd5^Jq\x148\xbd\xc4\xb2\xc1\xce\xd2\xe2\xa4.\x15\xb4\xbb\xb1\xdf\x9a\x8b\x92y\ng\xef\xadx\x0f\x1a\xe4\x91t\x85\xbf\x8c\x93\x17\xb8\xf9\xc6c\x00\xadu\x87T\xc8\xee\xac)\xe5\x15:U\x89\xbf\x86uHb\x9d\xf1\xef\x18\x0eK0N-\xc9\x02\x98?X\x19}s\x17CY\x06-\x05;\xfe\xfbk\x9c\x97C\xef\"\x12Se\xd5\xd7k\xd6;\n"
)

#s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

password = "ASF{MucH_s4fE_s0_StR0nKk_w0W}"

with socket.create_connection((HOST, PORT), timeout=3000.0) as s:

    s.connect((HOST, PORT))
    """
    #Handshake
    s.sendall(bytes([0x04,0xf0,0x0d,0xba,0xbe]))
    rep = s.recv(4096)
    print("Réponse du serveur:", rep)
    """
    # Commande HELP
    payload = bytes([0x01,0x07,0x00,0x05])+b"STAMP"
    s.sendall(payload)

    rep = s.recv(4096)
    print("Réponse du serveur:", rep)
    """
    # STAMP
    data = "test.lb1"
    nb_octets = len(data.encode("utf-8"))
    payload = bytes([0x01,0x08,0x00])+nb_octets.to_bytes(1, "big")+data.encode("utf-8")
    s.sendall(payload)

    rep = s.recv(4096)
    print("Réponse du serveur:", rep)
    """
    """
    # AUTHENTICATE
    data = password
    nb_octets = len(data.encode("utf-8"))
    payload = bytes([0x01,0x05,0x00])+nb_octets.to_bytes(1, "big")+data.encode("utf-8")
    s.sendall(payload)

    rep = s.recv(4096)
    print("Réponse du serveur:", rep)


    
    """
    """
    # REBOOT
    payload = bytes([0x01,0x06,0x00,0x00])
    s.sendall(payload)

    rep = s.recv(4096)
    print("Réponse du serveur:", rep)
    """

        
    """
    # UPLOAD
    with open("test.lb1", "rb") as f:
        data = f.read()

    """
    data = "test.lb2".encode("utf-8")+b"\x00"+data_stamp
    nb_octets = len(data)
    payload = bytes([0x01,0x04])+nb_octets.to_bytes(2, "big")+data
    s.sendall(payload)
    
    rep = s.recv(4096)
    print("Réponse du serveur:", rep)
    """
    # LS
    data = "."
    nb_octets = len(data.encode("utf-8"))
    payload = bytes([0x01,0x02,0x00])+nb_octets.to_bytes(1, "big")+data.encode("utf-8")
    s.sendall(payload)

    rep = s.recv(4096)
    print("Réponse du serveur:", rep)
    """
    
    # DOWNLOAD
    data = "test.lb2"
    nb_octets = len(data.encode("utf-8"))
    payload = bytes([0x01,0x03,0x00])+nb_octets.to_bytes(1, "big")+data.encode("utf-8")
    s.sendall(payload)

    rep = s.recv(4096)
    print("Réponse du serveur:", rep)


    """
    
    # DOWNLOAD
    data = "ciasys_stamped.lb2"
    nb_octets = len(data.encode("utf-8"))
    payload = bytes([0x01,0x03,0x00])+nb_octets.to_bytes(1, "big")+data.encode("utf-8")
    s.sendall(payload)

    rep = s.recv(4096)
    print("Réponse du serveur:", rep)
    """