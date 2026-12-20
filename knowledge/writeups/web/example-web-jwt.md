# Example: JWT login to admin

This is a format example, not a real machine write-up.

## Recon

- HTTP login page
- Cookie contains a JWT
- Decoded header shows `alg: HS256`
- Payload contains `role: user`

## Foothold

- Try `alg: none` with the signature removed.
- If rejected, try a small HMAC secret wordlist.
- Change `role` to `admin` and replay the token.

## Privilege escalation

The application trusts the role claim, so admin access is enough for the flag
in this example.

## Lessons

- Always decode JWTs before fuzzing.
- Test both `alg: none` and weak HMAC secrets.
- Check whether role/tenant claims are enforced server-side.
