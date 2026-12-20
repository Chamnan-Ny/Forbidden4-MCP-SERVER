# Crypto A5/1 (crypto, 380p, 12 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B8FA0C7EAB3A9E55`
> Repository: p4-team/ctf
> Original path: 2018-08-18-whitehat/crypto_a51/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-08-18-whitehat/crypto_a51/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2018 08 18 Whitehat
**Difficulty:** 

## Description

The most important part is the chatbot loop: We can see here that the bot creates encrypted channel using the secret key we provide. Then it's waiting for commands. There are 2 interesting special command -> secret and super. First one sends us the flag, but it can only be invoked after super. The problem is that super triggers changing the encrypted channel to use a different secret key, which we don't know. We need to invoke super command, and then issue secret command to get back the flag. However super will change the secret key, and from this point the server won't be able to properly decrypt our messages, and we won't be able to decrypt messages from the server.

## Concept

The most important part is the chatbot loop: We can see here that the bot creates encrypted channel using the secret key we provide. Then it's waiting for commands. There are 2 interesting special command -> secret and super. First one sends us the flag, but it can only be invoked after super. The problem is that super triggers changing the encrypted channel to use a different secret key, which we don't know. We need to invoke super command, and then issue secret command to get back the flag. However super will change the secret key, and from this point the server won't be able to properly decrypt our messages, and we won't be able to decrypt messages from the server.

## Objective

Reproduce the documented solution for Crypto A5/1 (crypto, 380p, 12 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Getting the flag
- Getting the flag (command 2)
- Getting the flag (command 3)

## Tools

python

## Phases

### flag_recovery: Getting the flag

The idea of the attack is pretty simple now: 1. Connect to the server. 2. Send super message. 3. Send some random message, just so we can get back response from server encrypted with secret key. Repeat this if we get message which is too short (like Hey) or is ambigious (like length 24). Save the timestamp used by server. 4. XOR the ciphertext with known plaintext message with the same length to recover keystream. 5. Encrypt secret using the keystream by XORing and send the encrypted secret with

```c
bool A51Comm::send_raw_hex(const std::string& data)
{
    std::cout<<"========================== SEND RAW START =========================="<<"\n";
    timestamp = partnerTimestamp;
	uint64_t dataLength = data.length()/2;
    std::cout << "timestamp: " << timestamp << "\n";
    std::cout << "data-length: " << dataLength << '\n';
	const char* payload = hex_to_string(data).c_str();
	// send in form: p64(timestamp) + p64(data-length) + encrypted
	write(fdOut, &timestamp, 8);
	write(fdOut, &dataLength, 8);
	write(fdOut, payload, dataLength);
    std::cout<<"========================== SEND RAW END =========================="<<"\n";
	return true;
}
```

### flag_recovery: Getting the flag (command 2)

The idea of the attack is pretty simple now: 1. Connect to the server. 2. Send super message. 3. Send some random message, just so we can get back response from server encrypted with secret key. Repeat this if we get message which is too short (like Hey) or is ambigious (like length 24). Save the timestamp used by server. 4. XOR the ciphertext with known plaintext message with the same length to recover keystream. 5. Encrypt secret using the keystream by XORing and send the encrypted secret with

```c
A51Comm a51Comm(key, COMM_TIMEOUT, sockfd, sockfd);
   
   a51Comm.send(std::string("Hi"));
   a51Comm.receive(input);
   puts(input.c_str());

   a51Comm.send(std::string("super"));
   a51Comm.receive(input);
   puts(input.c_str());
   
   a51Comm.send(std::string("aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"));
   a51Comm.receive(input);
   puts(input.c_str());
   
  while(true) {
	   fgets(buffer, BUFF_LEN, stdin);
	   buffer[strcspn(buffer, "\n")] = 0;
	   if (!a51Comm.send_raw_hex(std::string(buffer))) {
		// some error occured
		fprintf(stderr, "Some error occured at send\n");
		exit(1);
		}
		if (!a51Comm.receive(input)) {
			// some error occured
			fprintf(stderr, "Some error occured at receive\n");
			exit(1);
		}
		puts(input.c_str());
   }
```

### flag_recovery: Getting the flag (command 3)

The idea of the attack is pretty simple now: 1. Connect to the server. 2. Send super message. 3. Send some random message, just so we can get back response from server encrypted with secret key. Repeat this if we get message which is too short (like Hey) or is ambigious (like length 24). Save the timestamp used by server. 4. XOR the ciphertext with known plaintext message with the same length to recover keystream. 5. Encrypt secret using the keystream by XORing and send the encrypted secret with

```python
import codecs

from crypto_commons.generic import xor_string

def main():
    responses = {}
    with codecs.open("records.txt") as input_file:
        for line in input_file:
            if "" in line:
                response = line[line.index("") + 11:-1]
                responses[len(response)] = response
    length = raw_input("len: ")
    payload = raw_input("raw payload: ").decode("hex")
    s = responses[int(length)]
    xor_key = xor_string(s, payload)
    print('secret', xor_string("secret", xor_key).encode("hex").upper())
    print('How are you?', xor_string("How are you?", xor_key).encode("hex").upper())
    flag_ct = raw_input("flag payload")
    how_ct = raw_input("'How are you?' payload")
    xor_key = xor_string(how_ct.decode("hex"), responses[56])
    print(xor_string(flag_ct.decode("hex"), xor_key))

main()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2018-08-18-whitehat/crypto_a51/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-08-18-whitehat/crypto_a51/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
