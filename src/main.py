import socket

def start_server():
    try:
        server = socket.create_server(('127.0.0.1',2000))
        server.listen(10)
        while True:
            print('Working...')
            client_socket, address = server.accept()
            data = client_socket.recv(1024).decode('utf-8')
            content = load_page_from_get_request(data)
            client_socket.send(content)
            client_socket.shutdown(socket.SHUT_WR)
    except KeyboardInterrupt:
        server.close()
        print('Server is closed')

def load_page_from_get_request(request_data):
    HDRS = 'HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\n\r\n'
    HDRS_404 = 'HTTP/1.1 404 OK\r\nContent-Type: text/html; charset=utf-8\r\n\r\n'
    path = request_data.split(' ')[1]
    responce = ''
    if path == '/':
        path = '/home.html'
    try:
        with open('src/views/' + path.lstrip('/'), 'rb') as file:
            responce = file.read()
        return HDRS.encode('utf-8') + responce
    except FileNotFoundError:
        return (HDRS_404 + 'Sorry, this page does not exist :(').encode('utf-8')

if __name__ == '__main__':
    start_server()
