# Java Code Analysis!?!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B14F04093544F96B`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2023/Web_Exploitation/Java_Code_Analysis.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Web_Exploitation/Java_Code_Analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/355

## Concept

Challenge information Solution References

## Objective

Reproduce the documented solution for Java Code Analysis!?! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Analyse the source code
- Analyse the source code (command 2)
- Analyse the source code (command 3)

## Tools

file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/355

**Expected:** Level: Medium
Points: 300
Tags: picoCTF 2023, Web Exploitation
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: Nandan Desai

Description:
BookShelf Pico, my premium online book-reading service.

I believe that my website is super secure. I challenge you to prove me wrong by reading the 'Flag' book!

Here are the credentials to get you started:

Username: "user"
Password: "user"

Source code can be downloaded here.
Website can be accessed here!.

Hints:
1. Maybe try to find the JWT Signing Key ("secret key") in the source code? Maybe it's hardcoded somewhere? 
   Or maybe try to crack it?
2. The 'role' and 'userId' fields in the JWT can be of interest to you!
3. The 'controllers', 'services' and 'security' java packages in the given source code might need your 
   attention. We've provided a README.md file that contains some documentation.
4. Upgrade your 'role' with the new (cracked) JWT. And re-login for the new role to get reflected in 
   browser's localStorage.

### exploitation: Analyse the source code

Then we check out the source code. First we unpack the Zip-file and search for anything JWT-related We also look for files related to password and secret In the file SecretGenerator.java we find the secret key to sign the token (1234). And in BookShelfConfig.java we find more info about what the settings for the Admin user should be Finally, in Role.java we get more info about the role ID. So the value for Admin ought to be either 2 or 3.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2023/Web_Explotation/Java_Code_Analysis]
└─$ unzip bookshelf-pico.zip
Archive:  bookshelf-pico.zip
   creating: gradle/
   creating: gradle/wrapper/
  inflating: gradle/wrapper/gradle-wrapper.jar
  inflating: gradle/wrapper/gradle-wrapper.properties
   creating: src/
   creating: src/main/
   creating: src/main/java/
   creating: src/main/java/io/
   creating: src/main/java/io/github/
   creating: src/main/java/io/github/nandandesai/
   creating: src/main/java/io/github/nandandesai/pico/

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2023/Web_Explotation/Java_Code_Analysis]
└─$ grep -iR jwt src
src/main/java/io/github/nandandesai/pico/security/JwtService.java:import com.auth0.jwt.JWT;
src/main/java/io/github/nandandesai/pico/security/JwtService.java:import com.auth0.jwt.JWTVerifier;
src/main/java/io/github/nandandesai/pico/security/JwtService.java:import com.auth0.jwt.algorithms.Algorithm;
src/main/java/io/github/nandandesai/pico/security/JwtService.java:import com.auth0.jwt.exceptions.JWTVerificationException;
src/main/java/io/github/nandandesai/pico/security/JwtService.java:import com.auth0.jwt.interfaces.DecodedJWT;
src/main/java/io/github/nandandesai/pico/security/JwtService.java:import io.github.nandandesai.pico.security.models.JwtUserInfo;
src/main/java/io/github/nandandesai/pico/security/JwtService.java:public class JwtService {
src/main/java/io/github/nandandesai/pico/security/JwtService.java:    public JwtService(SecretGenerator secretGenerator){
src/main/java/io/github/nandandesai/pico/security/JwtService.java:        return JWT.create()
src/main/java/io/github/nandandesai/pico/security/JwtService.java:    public JwtUserInfo decodeToken(String token) throws JWTVerificationException {
src/main/java/io/github/nandandesai/pico/security/JwtService.java:        JWTVerifier verifier = JWT.require(algorithm)
src/main/java/io/github/nandandesai/pico/security/JwtService.java:        DecodedJWT jwt = verifier.verify(token);
src/main/java/io/github/nandandesai/pico/security/JwtService.java:        Integer userId = jwt.getClaim(CLAIM_KEY_USER_ID).asInt();
src/main/java/io/github/nandandesai/pico/security/JwtService.java:        String email = jwt.getClaim(CLAIM_KEY_EMAIL).asString();
src/main/java/io/github/nandandesai/pico/security/JwtService.java:        String role = jwt.getClaim(CLAIM_KEY_ROLE).asString();
src/main/java/io/github/nandandesai/pico/security/JwtService.java:        return new JwtUserInfo().setEmail(email)
src/main/java/io/github/nandandesai/pico/security/models/JwtUserInfo.java:* This class will hold the claim values that are extracted from the JWT
src/main/java/io/github/nandandesai/pico/security/models/JwtUserInfo.java:public class JwtUserInfo {
src/main/java/io/github/nandandesai/pico/security/ReauthenticationFilter.java:import com.auth0.jwt.exceptions.JWTVerificationException;
src/main/java/io/github/nandandesai/pico/security/ReauthenticationFilter.java:import io.github.nandandesai.
```

### exploitation: Analyse the source code (command 2)

Then we check out the source code. First we unpack the Zip-file and search for anything JWT-related We also look for files related to password and secret In the file SecretGenerator.java we find the secret key to sign the token (1234). And in BookShelfConfig.java we find more info about what the settings for the Admin user should be Finally, in Role.java we get more info about the role ID. So the value for Admin ought to be either 2 or 3.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF_2023/Web_Explotation/Java_Code_Analysis/src]
└─$ grep -iRl password .
./main/java/io/github/nandandesai/pico/configs/BookShelfConfig.java
./main/java/io/github/nandandesai/pico/controllers/UserController.java
./main/java/io/github/nandandesai/pico/dto/requests/UpdateUserPasswordRequest.java
./main/java/io/github/nandandesai/pico/dto/requests/UserLoginRequest.java
./main/java/io/github/nandandesai/pico/dto/requests/UserSignUpRequest.java
./main/java/io/github/nandandesai/pico/models/User.java
./main/java/io/github/nandandesai/pico/security/models/UserSecurityDetails.java
./main/java/io/github/nandandesai/pico/security/ReauthenticationFilter.java
./main/java/io/github/nandandesai/pico/security/SecurityConfig.java
./main/java/io/github/nandandesai/pico/services/UserService.java
./main/java/io/github/nandandesai/pico/validators/PasswordConstraintValidator.java
./main/java/io/github/nandandesai/pico/validators/ValidPassword.java
./main/resources/public/assets/pdf.worker.es5.v2.5.207.js
./main/resources/public/main.e4577fe86905373d4f38.js

┌──(kali㉿kali)-[/mnt/…/picoCTF_2023/Web_Explotation/Java_Code_Analysis/src]
└─$ grep -iRl secret .
./main/java/io/github/nandandesai/pico/security/JwtService.java
./main/java/io/github/nandandesai/pico/security/SecretGenerator.java
./main/resources/public/assets/pdf.worker.es5.v2.5.207.js
```

### exploitation: Analyse the source code (command 3)

Then we check out the source code. First we unpack the Zip-file and search for anything JWT-related We also look for files related to password and secret In the file SecretGenerator.java we find the secret key to sign the token (1234). And in BookShelfConfig.java we find more info about what the settings for the Admin user should be Finally, in Role.java we get more info about the role ID. So the value for Admin ought to be either 2 or 3.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF_2023/Web_Explotation/Java_Code_Analysis/src]
└─$ cat ./main/java/io/github/nandandesai/pico/security/SecretGenerator.java
package io.github.nandandesai.pico.security;

import io.github.nandandesai.pico.configs.UserDataPaths;
import io.github.nandandesai.pico.utils.FileOperation;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.io.IOException;
import java.nio.charset.Charset;

@Service
class SecretGenerator {
    private Logger logger = LoggerFactory.getLogger(SecretGenerator.class);
    private static final String SERVER_SECRET_FILENAME = "server_secret.txt";

    @Autowired
    private UserDataPaths userDataPaths;

    private String generateRandomString(int len) {
        // not so random
        return "1234";
    }

    String getServerSecret() {
        try {
            String secret = new String(FileOperation.readFile(userDataPaths.getCurrentJarPath(), SERVER_SECRET_FILENAME), Charset.defaultCharset());
            logger.info("Server secret successfully read from the filesystem. Using the same for this runtime.");
            return secret;
        }catch (IOException e){
            logger.info(SERVER_SECRET_FILENAME+" file doesn't exists or something went wrong in reading that file. Generating a new secret for the server.");
            String newSecret = generateRandomString(32);
            try {
                FileOperation.writeFile(userDataPaths.getCurrentJarPath(), SERVER_SECRET_FILENAME, newSecret.getBytes());
            } catch (IOException ex) {
                ex.printStackTrace();
            }
            logger.info("Newly generated secret is now written to the filesystem for persistence.");
            return newSecret;
        }
    }
}
```

### analysis: Modify the token

We need to change the payload to the following and create a new valid signature. Note that both exp and iat are Unix epoch timestamps and will differ in your case! We use https://www.jwt.io/ in JWT Encode for this

Documented artifact:
{
  "role": "Admin",
  "iss": "bookshelf",
  "exp": 1784541379,
  "iat": 1783936579,
  "userId": 2,
  "email": "admin"
}

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2023/Web_Exploitation/Java_Code_Analysis.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Web_Exploitation/Java_Code_Analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
