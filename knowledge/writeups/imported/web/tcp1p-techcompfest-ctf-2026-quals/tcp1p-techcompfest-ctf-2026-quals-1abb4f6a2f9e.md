# hyper + HTTP/3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DB2CB98801EE10C6`
> Repository: TCP1P/TECHCOMPFEST-CTF-2026-Quals
> Original path: Web/http3 0day/src/h3/docs/PROPOSAL.md
> Source: https://github.com/TCP1P/TECHCOMPFEST-CTF-2026-Quals/blob/4dec18a5eed508ac09170bd85b36455c32d3de6f/Web/http3%200day/src/h3/docs/PROPOSAL.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** TECHCOMPFEST CTF 2026 Quals
**Difficulty:** 

## Description

What would be the goals of this effort, and what wouldn't be. Provide a standalone HTTP/3 crate. This is similar to what we did with h2. This allows folks that want more control over HTTP/3 specifically to be able to do so. Or people may wish to reduce their dependencies to the bare minimum, and thus don’t want to include crates supporting HTTP/1 and 2 (like hyper does). We have the h3 crate name already reserved, as one option. It shouldn’t decide on synchronization or runtime needs. Allow users to provide their own QUIC implementation. There are several QUIC implementations already, and new ones could appear in kernels instead of user-space. Implementing QUIC also requires picking a TLS im

## Concept

What would be the goals of this effort, and what wouldn't be. Provide a standalone HTTP/3 crate. This is similar to what we did with h2. This allows folks that want more control over HTTP/3 specifically to be able to do so. Or people may wish to reduce their dependencies to the bare minimum, and thus don’t want to include crates supporting HTTP/1 and 2 (like hyper does). We have the h3 crate name already reserved, as one option. It shouldn’t decide on synchronization or runtime needs. Allow users to provide their own QUIC implementation. There are several QUIC implementations already, and new ones could appear in kernels instead of user-space. Implementing QUIC also requires picking a TLS im

## Objective

What would be the goals of this effort, and what wouldn't be. Provide a standalone HTTP/3 crate. This is similar to what we did with h2. This allows folks that want more control over HTTP/3 specifically to be able to do so. Or people may wish to reduce their dependencies to the bare minimum, and thus don’t want to include crates supporting HTTP/1 and 2 (like hyper does). We have the h3 crate name already reserved, as one option. It shouldn’t decide on synchronization or runtime needs. Allow users to provide their own QUIC implementation. There are several QUIC implementations already, and new ones could appear in kernels instead of user-space. Implementing QUIC also requires picking a TLS im

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The Proposed Stack
- mod server
- mod server` (command 2)
- mod server` (command 3)

## Phases

### analysis: The Proposed Stack

hyper::proto::h3 - The module integrating hyper with the h3 crate. This includes connection management, runtime integration, Service and HttpBody usage. h3 - The bulk of this proposal. This implements HTTP/3 data structures and futures, without managing connections or spawning tasks. QUIC - The underlying transport library. This proposal assumes other libraries will implement QUIC. In Section 5, this proposal outlines how to plug h3 together with different QUIC libraries.

**Expected:** +--------------------------------+
                |                                |
                |                                |
                |        hyper::proto::h3        |
                |                                |
                |                                |
                +--------------------------------+

                +--------------------------------+
                |                                |
                |                                |
            ->  |               h3               |  <-
                |                                |
                |                                |
                +--------------------------------+

                +--------------------------------+
                |                                |
                |                                |
                |              QUIC              |
                |                                |
                |

### analysis: `mod server`

A struct Connection is the main type used here. After creating some sort of QUIC endpoint listener, and optionally with some configure, it would be used to create a Connection. server::handshake(connection) - An async function that uses default config, and sets up the required streams to manage an HTTP/3 connection (control streams, qpack), returning a server::Connection. Connection::builder().max_field_section_size(1024 * 32).handshake(connection) - A builder can change the configuration, and t

```rust
impl, B: Buf> Connection {
    pub async fn accept(&mut self)
        -> Result, RequestStream), Error>;
}
```

**Expected:** returning a server::Connection.

### analysis: `mod server` (command 2)

A struct Connection is the main type used here. After creating some sort of QUIC endpoint listener, and optionally with some configure, it would be used to create a Connection. server::handshake(connection) - An async function that uses default config, and sets up the required streams to manage an HTTP/3 connection (control streams, qpack), returning a server::Connection. Connection::builder().max_field_section_size(1024 * 32).handshake(connection) - A builder can change the configuration, and t

```rust
impl RequestStream {
    /// Receive some of the request body.
    pub async fn recv_data(&mut self) -> Result, Error>;

    /// Receive an optional set of trailers for the request.
    pub async fn recv_trailers(&mut self) -> Result, Error>;
}

impl, B: Buf> RequestStream {
    /// Send a response for the request.
    pub async fn send_response(&mut self: Response) -> Result;
    
    /// Send some data on the response body.
    pub async fn send_data(&mut self, buf: B) -> Result;
    
    /// Send a set of trailers to end the response.
    pub async fn send_trailers(&mut self, trailers: HeaderMap) -> Result;
}
```

**Expected:** returning a server::Connection.

### analysis: `mod server` (command 3)

A struct Connection is the main type used here. After creating some sort of QUIC endpoint listener, and optionally with some configure, it would be used to create a Connection. server::handshake(connection) - An async function that uses default config, and sets up the required streams to manage an HTTP/3 connection (control streams, qpack), returning a server::Connection. Connection::builder().max_field_section_size(1024 * 32).handshake(connection) - A builder can change the configuration, and t

```rust
impl, B> RequestStream {
    /// Split this "bidi" `RequestStream` into two sides, one with
    /// a `SendStream` and the other with a `RecvStream`.
    pub fn split(self)
       -> (RequestStream, B>, RequestStream);
}
```

**Expected:** returning a server::Connection.

### analysis: `mod client`

NOTE: I have punted on building out an API for the client. However, much of the design is similar, with the major change being that requests are *sent* instead of *accepted*. A struct Connection would be the main type used. Constructing one requires a QUIC transport, and optionally some configuration. client::handshake(connection) Connection::builder().max_field_section_size(1024 * 64).handshake(connection) A client::Connection can then be used to send requests: It may be worth sketching out how

```rust
impl, B: Buf> Connection {
    /// Polls for when the client can send a new request.
    pub fn poll_ready(&mut self, cx: &mut Context) -> Poll>;
    
    pub fn send_request(&mut self, req: http::Request)
        -> Result, Error>;
}
```

### analysis: Connections

Regardless of the peer’s “role” (client or server), there are similar requirements of the connection. They must be able to create unidirectional (send) streams. The control stream QPACK Server’s can send push streams They must be able to accept unidirectional (receive) streams. The remote’s control stream The remote’s QPACK streams Clients can accept push streams For now, only clients can *create* bidirectional (send and receive) streams, to send a request and receive a response. For now, only s

```rust
trait Connection {
    type SendStream: SendStream;
    type RecvStream: RecvStream;
    type BidiStream: SendStream + RecvStream;
    type Error;
    
    // Accepting streams
 
    fn poll_accept_bidirectional_stream(self: Pin, cx: &mut Context)
        -> Poll, Self::Error>>;
           
    fn poll_accept_recv_stream(self: Pin, cx: &mut Context)
        -> Poll, Self::Error>>;
        
    // Creating streams
    
    fn poll_open_bidirectional_stream(self: Pin, cx: &mut Context)
        -> Poll>;

    fn poll_open_send_stream(self: Pin, cx: &mut Context)
        -> Poll>;
}
```

**Expected:** return an error when called.

### analysis: Streams

Streams over a single connection can be used to send data, receive data, or both. There a few ways we can allow plugging in generic support for streams: futures::Stream and futures::Sink io::AsyncRead and io::AsyncWrite Defining our own custom SendStream and ReceiveStream traits We can add new methods (with default implementations) if we control the traits. The trait names can be clearer (h3::transport::SendStream vs Stream>) It can cause more boilerplate when integrating with other libraries th

```rust
trait SendStream {
    type Error; // bounds?
    
    /// Polls that the stream is ready to send more data.
    // Q: Should this be Pin?
    fn poll_ready(&mut self, cx: &mut Context) -> Poll>;
    
    fn send_data(&mut self, data: B) -> Result;
    
    // fn poll_flush?
    
    fn poll_finish(&mut self, cx: &mut Context) -> Poll>;
    
    fn reset(&mut self, reset_code: u64);
}
```

### analysis: Streams (command 2)

Streams over a single connection can be used to send data, receive data, or both. There a few ways we can allow plugging in generic support for streams: futures::Stream and futures::Sink io::AsyncRead and io::AsyncWrite Defining our own custom SendStream and ReceiveStream traits We can add new methods (with default implementations) if we control the traits. The trait names can be clearer (h3::transport::SendStream vs Stream>) It can cause more boilerplate when integrating with other libraries th

```rust
trait RecvStream {
    type Buf: Buf;
    type Error; // bounds?
    
    // Poll for more data received from the remote on this stream.
    fn poll_data(&mut self, cx: &mut Context)
       -> Poll, Self::Error>>;
       
    fn stop_sending(&mut self, error_code: u64);
}
```

### analysis: Streams (command 3)

Streams over a single connection can be used to send data, receive data, or both. There a few ways we can allow plugging in generic support for streams: futures::Stream and futures::Sink io::AsyncRead and io::AsyncWrite Defining our own custom SendStream and ReceiveStream traits We can add new methods (with default implementations) if we control the traits. The trait names can be clearer (h3::transport::SendStream vs Stream>) It can cause more boilerplate when integrating with other libraries th

```rust
trait BidiStream: SendStream + RecvStream {
    type SendStream: SendStream;
    type RecvStream: RecvStream;
    
    fn split(self) -> (Self::SendStream, Self::RecvStream);
}
```

## Source

- Repository: `TCP1P/TECHCOMPFEST-CTF-2026-Quals`
- Path: `Web/http3 0day/src/h3/docs/PROPOSAL.md`
- Commit: `4dec18a5eed508ac09170bd85b36455c32d3de6f`
- URL: https://github.com/TCP1P/TECHCOMPFEST-CTF-2026-Quals/blob/4dec18a5eed508ac09170bd85b36455c32d3de6f/Web/http3%200day/src/h3/docs/PROPOSAL.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
