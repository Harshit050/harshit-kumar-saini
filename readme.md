 UDP Protocol Implementation (RFC 768) in Python

This mini-assignment demonstrates a basic implementation of the User Datagram Protocol (UDP) based on [RFC 768](https://datatracker.ietf.org/doc/html/rfc768), using Python's built-in `socket` library. It is designed as part of my MSc Cyber Security coursework to explore low-level networking and protocol behavior.

 Project Structure

- `udp_server.py`: Listens for incoming UDP messages and responds with acknowledgments.
- `udp_client.py`: Sends a message to the server and receives a response.
- `README.md`: Documentation and usage instructions.

How to Run

1. Start the Server
   ```bash
   python udp_server.py
   ```
   Output:
   ```
   UDP Server is up and listening...
   ```

2. Run the Client
   ```bash
   python udp_client.py
   ```
   Output:
   ```
   Received from server: ACK: Hello UDP Server!
   ```

 Security Considerations

- Input validation to prevent buffer overflow.
- Timestamp logging for message tracking.
- Modular design for future enhancements like checksum simulation or encryption.

 RFC Reference

This implementation follows the structure and behavior outlined in [RFC 768](https://datatracker.ietf.org/doc/html/rfc768), which defines the UDP header format and its connectionless nature.

Author

Harshit  
MSc Cyber Security  
Passionate about protocol design, system optimization, and ethical networking.

 License

This project is open-source and free to use under the MIT License.

