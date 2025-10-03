import socket
o=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
o.bind(("localhost",12345))
'''print(host)
port=12345
o.bind(( host, port))'''
o.listen(1)
print("waiting for a connection..")
client_socket,address=o.accept()
print(f"connect{address}")
client_socket.sendall(b"Hello")
client_socket.close()
o.close()

'''while True:
    s, add=o.accept()
    print("got",add)
    s1="beauty"
    s.send(s1.decode())
    s.close()'''
